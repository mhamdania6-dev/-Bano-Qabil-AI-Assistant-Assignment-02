from rag_engine import ask_bano_qabil

question = "What is the exact date of the next Bano Qabil registration opening?"

result = ask_bano_qabil(question)

print("QUESTION:", question)
print("\nANSWER:")
print(result["answer"])

print("\nSOURCES:")
for source in result["sources"]:
    print(source["title"], "|", source["source"])
