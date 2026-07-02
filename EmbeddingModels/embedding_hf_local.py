from langchain_huggingface import HuggingFaceEmbeddings



embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documents = [
    "This is a test document.",
    "It contains multiple sentences.",
    "The embedding model will convert it into a vector.",
]



vector = embedding.embed_documents(documents)

print(str(vector))
