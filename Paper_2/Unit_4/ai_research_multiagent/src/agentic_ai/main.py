from agentic_ai.graph import app

topic = input("Enter research topic: ")

result = app.invoke({"topic": topic})

print("\n--- RESEARCH ---\n")
print(result["research"])

print("\n--- SUMMARY ---\n")
print(result["summary"])

print("\n--- REVIEW ---\n")
print(result["review"])