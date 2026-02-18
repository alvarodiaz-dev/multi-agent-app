from langgraph.graph import StateGraph, START, END

from state import AgentState
from nodes.router_node import router_node
from nodes.exchange_node import exchange_node
from nodes.llm_node import llm_node

def build_graph():

    graph = StateGraph(AgentState)

    graph.add_node("router", router_node)
    graph.add_node("exchange_node", exchange_node)
    graph.add_node("llm_node", llm_node)

    graph.add_edge(START, "router")

    graph.add_conditional_edges(
        "router",
        lambda state: state["next_node"],
        {
            "exchange_node": "exchange_node",
            "llm_node": "llm_node"
        }
    )

    graph.add_edge("exchange_node", END)
    graph.add_edge("llm_node", END)

    return graph.compile()
