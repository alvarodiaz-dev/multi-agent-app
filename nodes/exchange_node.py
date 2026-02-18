from langchain_core.messages import AIMessage
from services.exchange_service import get_usd_to_pen

def exchange_node(state):
    result = get_usd_to_pen()

    state["messages"].append(
        AIMessage(content=result)
    )

    return state
