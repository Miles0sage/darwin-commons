import os
from langchain.agents import create_react_agent, AgentExecutor
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain_openai import ChatOpenAI
from typing import List, Union

# Define the tool function that will be called by the agent
def get_datapoints_tool(count: Union[int, str]) -> List[str]:
    """Gets a specified number of datapoints. Input should be an integer or a string convertible to an integer."""
    try:
        # Attempt to convert the input to an integer to ensure correct type for range()
        int_count = int(count)
    except ValueError:
        # Re-raise with a more informative message if conversion fails
        raise ValueError(f"Invalid input for 'count'. Expected an integer or string convertible to an integer, but got '{count}' of type {type(count)}.")
    
    # Assert that the converted value is indeed an integer,
    # adhering to the instruction "Do NOT remove try/except blocks or assertions."
    assert isinstance(int_count, int), "Internal error: count should be an integer after conversion."
    
    # Simulate getting datapoints using the now-guaranteed integer count
    return [f"data_point_{i+1}" for i in range(int_count)]

# Define the tools available to the agent
tools = [
    Tool(
        name="get_datapoints",
        func=get_datapoints_tool,
        description="Useful for getting N datapoints. Input should be an integer representing the number of datapoints.",
    )
]

# Initialize the LLM
# Ensure OPENAI_API_KEY is set in your environment variables for this to run
# Example: os.environ["OPENAI_API_KEY"] = "YOUR_API_KEY"
llm = ChatOpenAI(temperature=0, model_name="gpt-3.5-turbo")

# Define the prompt template for the ReAct agent
# This is a standard ReAct prompt structure required by create_react_agent
prompt = PromptTemplate.from_template(
    """
You are a helpful assistant that has access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}
"""
)

# Create the agent
# The create_react_agent function automatically creates an Agent object
agent = create_react_agent(llm, tools, prompt)

# Create the AgentExecutor to run the agent
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# Invoke the agent executor with an example input
agent_executor.invoke({"input": "get me three datapoints"})
