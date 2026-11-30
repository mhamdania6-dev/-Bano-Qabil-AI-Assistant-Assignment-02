from rag_engine import ask_bano_qabil


questions = [
    "What is Bano Qabil?",
    "Is Bano Qabil training free?",
    "How can students register for Bano Qabil?",
]


for question in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    result = ask_bano_qabil(question)

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")
    for source in result["sources"]:
        print(
            f'[{source["reference"]}] {source["title"]} '
            f'| Score: {source["score"]:.4f}'
        )
        print("URL:", source["source"])

    print(
        f'\nRetrieved: {result["retrieved_count"]}'
        f' | Used: {result["used_count"]}'
    )
