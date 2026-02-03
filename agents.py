from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

from state import AgentState
from system_prompts import ROUTER_AGENT_SYSTEM_PROMPT, NEWS_SYSTEM_PROMPT, SCAM_PROMPT, GENERAL_PROMPT

load_dotenv()

llm = ChatOpenAI(model="gpt-4.1-mini-2025-04-14")

def router_agent(state: AgentState):
    prompt = ChatPromptTemplate.from_messages([
        ("system", ROUTER_AGENT_SYSTEM_PROMPT),
        ("human" , "{input}")
    ])
    routing_chain = prompt | llm

    routing_category = routing_chain.invoke({"input" : state["input"]})

    return {"route" : routing_category.content}

def news_agent(state: AgentState):
    web_search_tool = TavilySearch(max_results=5)
    agent = create_agent(
        model=llm,
        system_prompt=NEWS_SYSTEM_PROMPT,
        tools=[web_search_tool]
    )

    result = agent.invoke({
        "messages" : [{
            "role" : "user",
            "content" : state["input"]
        }]
    })

    return {"response" : result["messages"][-1].content}

def scam_agent(state : AgentState):
    prompt = ChatPromptTemplate.from_messages([
        ("system", SCAM_PROMPT),
        ("human", "{input}")
    ])
    scam_chain = prompt | llm
    scam_response = scam_chain.invoke({"input": state["input"]})

    return {"response": scam_response.content}

def general_agent(state: AgentState):
    prompt = ChatPromptTemplate.from_messages([
        ("system", GENERAL_PROMPT),
        ("human", "{input}")
    ])

    general_chain = prompt | llm
    general_response = general_chain.invoke({"input": state["input"]})

    return {"response": general_response.content}


