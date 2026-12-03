from agent import ask_agent

while True:

    query = input("\nYou: ")

    if query.lower() in ["exit", "quit"]:
        break

    response = ask_agent(query)

    print("\nAI:", response)