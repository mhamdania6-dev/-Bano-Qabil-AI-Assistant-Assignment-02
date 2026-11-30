from retrieval import search_documents


test_questions = [
    "What courses does Bano Qabil offer?",
    "Is Bano Qabil training free?",
    "How can students register for Bano Qabil?"
]


def main():
    print("BANO QABIL RETRIEVAL EVALUATION")
    print("==============================")

    for question in test_questions:
        print("\nQuestion:", question)

        results = search_documents(question, top_k=4)

        print("Retrieved chunks:", len(results))

        if not results:
            print("WARNING: No relevant chunks returned.")
            continue

        for number, result in enumerate(results, start=1):
            print(f"\nResult {number}")
            print("ID:", result["id"])
            print("Score:", round(result["score"], 4))
            print("Title:", result["title"])
            print("Source:", result["source"])
            print("Text:", result["text"][:200].replace("\n", " "))

    print("\nRETRIEVAL EVALUATION FINISHED")


if __name__ == "__main__":
    main()
