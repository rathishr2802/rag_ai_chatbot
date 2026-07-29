from utils.load_documents import load_pdf
from utils.text_splitter import split_documents
from utils.embeddings import get_embeddings
from utils.vector_store import create_vector_store

# Step 1: Load the PDF
documents = load_pdf("documents/ml.pdf")

print(f"Loaded {len(documents)} pages")

# Step 2: Split into chunks
chunks = split_documents(documents)

print(f"Created {len(chunks)} chunks")

# Step 3: Create embedding model
embeddings = get_embeddings()

# Step 4: Create and save vector database
create_vector_store(chunks, embeddings)

print("✅ Vector database created successfully!")