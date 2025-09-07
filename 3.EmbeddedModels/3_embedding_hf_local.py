from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name = 'sentence-transformers/all-MiniLM-L6-v2')

documents  = ["Kathmandu is the capital of Nepal",
              "Paris is the Capital of France"
              "Washington DC is the capital of USA"]

vector = embedding.embed_documents(documents)

print (str(vector))