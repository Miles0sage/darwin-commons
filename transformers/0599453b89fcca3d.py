from typing import Annotated

from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.prebuilt import InjectedStore, create_react_agent
from langgraph.store.base import BaseStore
from langgraph.store.memory import InMemoryStore


@tool
def add(
    a,
    b,
    # store: Annotated[BaseStore, InjectedStore], # This argument is not used and causes serialization issues
):
    """Add 2 numbers"""
    return str(a + b)


agent = create_react_agent(
    model=ChatOpenAI(model="gpt-4.1-nano"),
    tools=[add],
    checkpointer=InMemorySaver(),
    store=InMemoryStore(),
    # version="v1",
)


for event in agent.stream(
    input={"messages": ["What is 1 + 1?"]},
    config={"configurable": {"thread_id": "abc"}},
):
    print(event)
