import numpy as np
from sentence_transformers import SentenceTransformer

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')

documents = [
    "Employees must apply leave 1 day before.",
    "Salary is credited on last working day.",
    "Working hours are 10 AM to 6:30 PM.",
    "Late login requires manager approval.",
    "Employees must inform team leader for permissions."
]

embeddings = model.encode(documents)

def search_context(query):
    query_vec = model.encode([query])
    scores = np.dot(embeddings, query_vec.T)
    return documents[np.argmax(scores)]