import json

from pathlib import Path
from test_embed import get_embedding, cosine_similarity

def load_documents(dir_path: Path) -> list[dict]:
    docs = []
 
    for path in dir_path.glob("*.md"):      
        docs.append({
        "filename": path.name,
        "text": path.read_text(encoding="utf-8"),
    })

    return docs



def build_or_load_index(docs_dir: Path, index_path: Path) -> list[dict]:

    if index_path.exists():
        data = json.loads(index_path.read_text(encoding="utf-8"))

    else:
        data = load_documents(docs_dir)

        for doc in data:
            doc["embedding"] = get_embedding(
                doc["text"],
                "RETRIEVAL_DOCUMENT"
            )

        index_path.write_text(
            json.dumps(data, indent=2),
            encoding="utf-8"
        )

    return data

if __name__ == "__main__":    

    index = build_or_load_index(Path("docs"), Path("index.json"))

    query = input("Ask ATLAS: ")
    query_vec = get_embedding(query, "RETRIEVAL_QUERY")

    results = []

    for doc in index:
        results.append({
            "score": cosine_similarity(doc["embedding"], query_vec),
            "filename": doc["filename"]
        })

    ranked = sorted(
        results,
        key=lambda x: x["score"],
        reverse=True
    )

    for result in ranked:
        print(f'{result["score"]:.4f}  {result["filename"]}')





#     
#     index = build_or_load_index(Path("docs"), Path("index.json"))
#     print(len(index), len(index[0]["embedding"]))








# doc = {
#     "filename": "notes.md",
#     "text": "hello world",
# }

# print(doc["filename"])         # read a value  -> "notes.md"
# doc["embedding"] = [0.1, 0.2]

# print(doc)

# folder = Path("docs")

# print(folder)

# for path in folder.glob("*.md"):
#     content = path.read_text(encoding="utf-8")
#     print(path.name)


# def load_users() -> list[dict]:
#     users = []
#     for name in ["alice", "bob"]:
#         users.append({"name" : name})
#     return users

# print(load_users())