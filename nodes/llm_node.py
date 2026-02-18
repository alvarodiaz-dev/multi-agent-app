import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage

load_dotenv()

llm = ChatOpenAI(
    model="gpt-5-nano",
    temperature=0.7
)

def llm_node(state):
    response = llm.invoke(state["messages"])

    state["messages"].append(
        AIMessage(content=response.content)
    )

    return state
