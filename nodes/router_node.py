def router_node(state):
    last_msg = state["messages"][-1].content.lower()

    if "tipo de cambio" in last_msg or "usd" in last_msg or "dolar" in last_msg:
        state["next_node"] = "exchange_node"
    else:
        state["next_node"] = "llm_node"

    return state
