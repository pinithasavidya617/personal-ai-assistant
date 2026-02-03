from state import AgentState


def input_guardrail(state : AgentState):
    input_text = state.get("input")
    blocked_words = {
        "bomb", "weapon", "drugs", "hack", "explosives", "terrorism"
    }

    for word in blocked_words:
        if word in input_text.lower():
            return {"blocked": True, "response" : "Your request has been blocked due to inappropriate content."}

    return {"blocked": False}