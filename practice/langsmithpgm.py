from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv



load_dotenv()

print ("langsmith is connected")

try:
    while True:
# prompt
        inputQuestion = input("Enter your Question")
#prompt = ChatPromptTemplate.from_template("Explain {topic} in one simple sentence.")
        prompt= ChatPromptTemplate.from_template(inputQuestion)

#2 Model
        model = ChatOpenAI(model="gpt-4o-mini", api_key= os.getenv("OPENAI_API_KEY"))

#3 Output Parser : turn model reply into plain text
        output_parser = StrOutputParser()

        print("All three pieces are ready")

        chain = prompt | model | output_parser

        answer = chain.invoke({})

        print(answer)

except KeyboardInterrupt:
    print("\nExiting!!")