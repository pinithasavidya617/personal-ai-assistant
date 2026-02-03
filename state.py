from typing import TypedDict


class AgentState(TypedDict):
    input : str
    route : str
    response : str
    blocked : bool
    reason : str