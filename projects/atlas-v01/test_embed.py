import math
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()


def get_embedding(text: str, task_type: str ="RETRIEVAL_DOCUMENT")-> list[float]:
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents= text,
        config=types.EmbedContentConfig(
            task_type= task_type,
            output_dimensionality=768,
        ),
    )
    vector = response.embeddings[0].values
    return vector

def cosine_similarity(vec_a: list[float], vec_b: list[float])->float: 

    if (len(vec_a) != len(vec_b)):
        raise ValueError("Vectors must be of the same dimension")

    dot_product = sum(a * b for a,b in zip(vec_a, vec_b))
    ln_vec_a = math.sqrt(sum(a ** 2 for a in vec_a))
    ln_vec_b = math.sqrt(sum(b ** 2 for b in vec_b))

    if ln_vec_a == 0 or ln_vec_b == 0:
        raise ZeroDivisionError("Vector magnitude cannot be zero")

    cosine = dot_product / (ln_vec_a * ln_vec_b)
    return cosine

if __name__ == "__main__":
    doc = get_embedding("PostgreSQL: B-tree indexes", "RETRIEVAL_DOCUMENT")
    query_db = get_embedding("My SQL query is slow on a huge table", "RETRIEVAL_QUERY")
    query_cake = get_embedding("How to bake a chocolate cake", "RETRIEVAL_QUERY")

    print(f"{cosine_similarity(doc, query_db):.4f}")
    print(f"{cosine_similarity(doc, query_cake):.4f}")