from rag_engine import ask_bano_qabil


def main():
    print("\n" + "=" * 65)
    print("             BANO QABIL AI ASSISTANT")
    print("=" * 65)
    print("Ask questions about Bano Qabil.")
    print("Type 'exit' or 'quit' to close the assistant.")

    while True:
        try:
            question = input("\nYou: ").strip()

            if question.lower() in ("exit", "quit"):
                print("\nThank you for using Bano Qabil AI Assistant.")
                break

            if not question:
                print("Please enter a question.")
                continue

            result = ask_bano_qabil(question)

            print("\nAssistant:")
            print(result["answer"])

            if result["sources"]:
                print("\nSources:")
                for source in result["sources"]:
                    print(
                        f'[{source["reference"]}] '
                        f'{source["title"]}'
                    )
                    print(f'    {source["source"]}')

        except KeyboardInterrupt:
            print("\n\nAssistant closed.")
            break

        except Exception as error:
            print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    main()
