

from langgraph.constants import START, END
from langgraph.graph import StateGraph

from agents import news_agent, router_agent, scam_agent, general_agent
from guardrails import input_guardrail
from state import AgentState


def input_decision(state : AgentState):
    if state.get("blocked"):
        return "end"
    return "router"

def router_decision(state : AgentState):
    if state["route"] == "news":
        return "news"
    elif state["route"] == "scam":
        return "scam"
    elif state["route"] == "general":
        return "general"
    else:
        return "end"

graph = StateGraph(AgentState)

graph.add_node("input_guard", input_guardrail)
graph.add_node("news_agent", news_agent)
graph.add_node("router_agent", router_agent)
graph.add_node("scam_agent", scam_agent)
graph.add_node("general_agent", general_agent)



# graph.add_edge(START, "input_guard")
graph.set_entry_point("input_guard")
graph.add_conditional_edges("input_guard", input_decision,
                            {"router": "router_agent", "end" : END})
graph.add_conditional_edges("router_agent", router_decision,
                            {
                                "news" : "news_agent",
                                "scam" : "scam_agent",
                                "general" : "general_agent",
                                "end" : END
                            })

graph.add_edge("news_agent", END)
graph.add_edge("scam_agent", END)
graph.add_edge("general_agent", END)


ai_assistant_compiled = graph.compile()