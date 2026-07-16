from services.retrieval_service import retrieve

question = input("Question : ")

results = retrieve(question)

print(results[
    [
        "video",
        "chunk_id",
        "similarity",
        "text"
    ]
])