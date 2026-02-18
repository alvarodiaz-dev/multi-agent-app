from langchain_core.messages import HumanMessage
from graph_builder import build_graph

def main():

    agent = build_graph()
    conversation_history = []

    print("Multi-Agent Ready (type 'exit')")

    while True:

        user_input = input("\nYou: ")

        if user_input == "exit":
            break

        conversation_history.append(
            HumanMessage(content=user_input)
        )

        result = agent.invoke({
            "messages": conversation_history,
            "next_node": ""
        })

        conversation_history = result["messages"]

        print("\nAI:", conversation_history[-1].content)

if __name__ == "__main__":
    main()
