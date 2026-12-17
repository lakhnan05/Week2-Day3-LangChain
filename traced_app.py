from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv
from langsmith import Client, uuid7
from datetime import datetime, timezone
import time
import asyncio



load_dotenv()

async def request(promptQuestion):
    userQuestion = ChatPromptTemplate.from_template(promptQuestion)
    model = ChatOpenAI(model="gpt-4o-mini", api_key= os.getenv("OPENAI_API_KEY"))
    output_parser = StrOutputParser()     
    chain = userQuestion | model | output_parser
    return chain

async def main():
    inputPrompts = [
    "What is GPU?",
    "What is the green house gas?",
    "How long a tortoise can live?"
    ]
    tracked_runs = []

    for i, prompt in enumerate(inputPrompts, start=1):
        run_id = uuid7()
        chainInput = await request(prompt)
        response = chainInput.invoke({"topic": prompt},
                                     config ={
                                         "run_id": run_id,
                                         "run_name": f"{prompt}",
                                         "tags": ["my-3-prompts"],
                                     })
        print(f"\n Question_{i}: ", prompt)
        print(f"\n Answer_{i}: ", response)
        tracked_runs.append((prompt, run_id))

        await asyncio.sleep(5)

    client = Client()
    project_name = os.getenv("LANGSMITH_PROJECT", "default")
    project = client.read_project(project_name=project_name)

    print("\nProject: ", project_name)
    run_rows =[]
    for run_number, (prompt, run_id) in enumerate(tracked_runs, start=1):
        async for trace in client.traces.query(
            project_id=str(project.id),
            trace_ids=[str(run_id)],
            selects=["ID", "NAME", "LATENCY_SECONDS", "TOTAL_TOKENS"],
        ):
            root = trace.root_run
            agg = trace.trace_aggregates

            name = root.name or prompt
            latency = f"{root.latency_seconds:.2f}s" if root.latency_seconds is not None else "N/A"
            tokens = agg.total_tokens if agg else None
            run_rows.append((run_number, name, latency, tokens))
    max_tokens = max(
    (tokens for _, _, _, tokens in run_rows if tokens is not None),
    default=None,
    )
    print(f"\n{'Runs':<9} {'Prompt Name':<30} {'Latency':<10} {'Total Tokens':<20}")
    for run_number, name, latency, tokens in run_rows:
        tokens_text = str(tokens) if tokens is not None else "N/A"
        marker = (
        "  <- the expensive one"
        if max_tokens is not None and tokens == max_tokens
        else ""
        )
        print(f"Run {run_number:<5} {name:<30} {latency:<10} {tokens_text} tokens    {marker}")
            
asyncio.run(main())