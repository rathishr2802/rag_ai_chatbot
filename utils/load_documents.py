from langchain_community.document_loaders import PyPDFLoader
file_path = "documents/ml.pdf"

def load_pdf(file_path):

    loader = PyPDFLoader(file_path)

    documents = loader.load()

    return documents