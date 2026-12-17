from langchain_community.document_loaders import TextLoader
from langchain_community.document_loaders import PyPDFLoader


# Text loader to load the content of a text file
loader = TextLoader("cricket_article.txt")
documentContent = loader.load()

print("Document content loaded successfully.")
print("Document content preview:")
print(documentContent[:10])  # Print the first 10 characters of the document content
print("/n/n")
print(documentContent[0].page_content)  # Print the full page content of the first document

# PDF loader to load the content of a PDF file

loader = PyPDFLoader("mealPlan.pdf") # Need package: pip install pypdf
documentContent = loader.load()
# This will return a list of Document objects, each representing a page in the PDF file. You can access the content of each page using the `page_content` attribute of the Document object.

# [
#     Document(
#         metadata={'source': 'file.txt'}, 
#         page_content='You are bright student.'
#     )
# ]

print("Document content loaded successfully.")
print("Document content preview:")
print(documentContent[0].page_content)  # Print the full page content of the first document


#other Loader - CSVLoader, UnstructuredFileLoader, UnstructuredPDFLoader, UnstructuredWordDocumentLoader, UnstructuredPowerPointLoader, UnstructuredMarkdownLoader, UnstructuredHTMLLoader, UnstructuredEPubLoader, OnlinePDFLoader, OnlineHTMLLoader, OnlineGitLoader  