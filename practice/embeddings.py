# Embeddings - convert to a list of numbers call a vector

## using hugging face fee or ocal model (free)


from langchain_huggingface import HuggingFaceEmbeddings
import gc

embeddings = HuggingFaceEmbeddings(model="all-MiniLM-L6-v2")

print ("Embedded model is ready")

del embeddings
gc.collect()

# Embeddings - convert to a list of numbers call a vector
## using openAI model  (paid) - need openApi 

from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()
apiKey = os.getenv("OPENAI_API_KEY")
openai_embeddings = OpenAIEmbeddings(model="text-embedding-3-small", api_key=apiKey)

text = "I love Python"
vector = openai_embeddings.embed_query(text)

print(vector)
print(type(vector))

print("Open AI embedding completed")