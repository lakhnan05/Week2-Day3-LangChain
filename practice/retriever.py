from langchain_openai import OpenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
#from langchain_community.vectorstores import FAISS # FASIS is not supported with my puthon version, so used other package InMemoryVectorStore
from dotenv import load_dotenv
import os

load_dotenv()
apiKey = os.getenv("OPENAI_API_KEY")
openai_embeddings = OpenAIEmbeddings(model="text-embedding-3-small", api_key=apiKey)

texts = [
    "Pythons is a programming language",
    "Javascript is a used for building websites",
    "Calculator can be programmed to do multipication",
    "Tiger is India national animal",
    "Dog is home pet"
]

vector_store = InMemoryVectorStore.from_texts(texts, openai_embeddings)
vector_store.dump("my_store")
print("All vector embedding are stored in store and save in my_store")

vector_store = InMemoryVectorStore.load("my_store", embedding=openai_embeddings)

retriever = vector_store.as_retriever(search_kwargs = {"k":2})

print ("Retriever is ready")

query = "tell me about animals"

results = retriever.invoke(query)

print("Question ", query)
print ("\nRelevant Information found:")

for r in results:
    print("-", r.page_content)