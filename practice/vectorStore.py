#vector store - storing embedding in store. It can be server or serverless

# embedding using local model
# from langchain_huggingface import HuggingFaceEmbeddings


# texts = [
#     "Pythons is a programming language",
#     "Javascript is a used for building websites"
#     "Calculator can be programmed to do multipication",
#     "Tiger is India national animal"
#     "Dog is home pet"
# ]

# embeddings = HuggingFaceEmbeddings(model="all-MiniLM-L6-v2")
# print ("Ready")
# --> write steps to store data to vector DB (refer open api section)


# Embeddings - convert to a list of numbers call a vector
## using openAI model  (paid) - need openApi 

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
# vector_embeddings = openai_embeddings.embed_query(texts) #- converts text into embeddings
# vector_store = FASIS.from_texts(texts, openai_embeddings)
vector_store = InMemoryVectorStore.from_texts(texts, openai_embeddings)
#vector_store.save_local("my_store") # FASIS metnod to save locally
vector_store.dump("my_store")
print("All vector embedding are stored in store and save in my_store")


#vector_store   = FASIS.load("my_store", embedding=openai_embeddings)
vector_store = InMemoryVectorStore.load("my_store", embedding=openai_embeddings)


query = "tell me about programming language"

results = vector_store.similarity_search(query, k=3)

print("Top match for ", query)

for r in results:
    print("-", r.page_content)

