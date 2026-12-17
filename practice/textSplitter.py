#text splitter

# Important -- chunk_size and chunck_overlap - to split the content

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader


# split text
long_text = """Python is a high-level, interpreted, general-purpose programming language created by Guido van Rossum and first released in 1991. Designed with an emphasis on code readability, it uses clean, English-like syntax and significant indentation to organize code blocks rather than relying on curly braces or semicolons. Because it is dynamically typed and features automatic memory management, developers can write and test programs rapidly without worrying about low-level hardware details. Python supports multiple programming paradigms, including procedural, object-oriented, and functional programming, making it adaptable to many coding styles. It comes with a comprehensive standard library—often described as "batteries included"—that handles everyday tasks such as file I/O, networking, and regular expressions right out of the box. Beyond its built-in tools, Python boasts a massive ecosystem of third-party packages like NumPy, Pandas, Django, and PyTorch. This versatility has made it a dominant language in fields ranging from web development and task automation to data science, artificial intelligence, and scientific computing. Its gentle learning curve makes it an ideal first language for beginners, while its power and scalability keep it indispensable for enterprise engineering teams. Running seamlessly across Windows, macOS, and Linux, Python allows developers to build cross-platform applications with minimal friction. Ultimately, Python bridges the gap between simple scripting and complex software architecture, empowering programmers to turn ideas into working solutions efficiently."""

splitter = RecursiveCharacterTextSplitter(chunk_size=80, chunk_overlap=10)

chunks = splitter.split_text(long_text)

print("No of Chunks: ", len(chunks))

for i, chunk in enumerate(chunks):
    print (f"\nChunks {i+1}:")
    print (chunk)

# splitting document

documents = TextLoader("cricket_article.txt").load()

splitter = RecursiveCharacterTextSplitter(chunk_size=80, chunk_overlap=10)

chunks = splitter.split_documents(documents)

print("No of Chunks: ", len(chunks))

for i, chunk in enumerate(chunks):
    print (f"\nChunks {i+1}:")
    print (chunk)