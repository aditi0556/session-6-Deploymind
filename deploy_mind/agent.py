from google.adk.agents.llm_agent import LlmAgent
from pydantic import BaseModel, Field
from datetime import date

class TodoItem(BaseModel):
    task: str = Field(description="Task name")
    due_date: str = Field(description="YYYY-MM-DD format")
    priority: str = Field(description="low/medium/high")

root_agent = LlmAgent(
    name="todo_agent",
    model="gemini-2.5-flash",
    instruction='''Generate todo items in exact JSON format,
    Make sure the format is strictly followed.
    Below is the fields you need to generate:
    1. task: Task name
    2. due_date: Due date in YYYY-MM-DD format
    3. priority: Priority of the task (low/medium/high)
    example output:
    {
        "task": "Call client",
        "due_date": "2023-10-10",
        "priority": "high"
    }
    ''',
    output_schema=TodoItem,
)







# from google.adk.agents import Agent
# import math

# from google.adk.tools import AgentTool

# def calculate_area(shape: str, value: float) -> dict:
#     """Calculate the area of a simple shape.

#     Args:
#         shape (str): The type of shape ("circle" or "square").
#         value (float): The radius (circle) or side length (square).

#     Returns:
#         dict: status and result or error msg.
#     """
#     if shape.lower() == "circle":
#         area = math.pi * value * value
#         return {"status": "success", "report": f"The area of the circle is {area:.2f}"} # make sure return is well defined.
#     elif shape.lower() == "square":
#         area = value * value
#         return {"status": "success", "report": f"The area of the square is {area:.2f}"}
#     else:
#         return {
#             "status": "error",
#             "error_message": f"Sorry, I can only calculate areas for circles and squares, not {shape}.",
#         }



# from google.adk.tools import google_search

# search_agent = Agent(
#     model='gemini-2.5-flash',
#     name='search_agent',
#     tools=[google_search],  # Using a custom tool
#     description='An assistant that helps with Query and search internet when needed.',
#     # change instruction to reflect google_search tool
#     instruction='''
#         You are a helpful Search assistant.
#         When the user asks about current events or factual information, use the google_search tool.
#         Always return a clear, short explanation.
#     '''
# )

# #create an agent as a tool
# search_agent_tool = AgentTool(search_agent)

# root_agent = Agent(
#     model='gemini-2.5-flash',
#     name='root_agent',
#     tools=[calculate_area],  # Using a custom tool
#     sub_agents=[search_agent],
#     description='An assistant that helps with simple math problems.',
#     instruction='''You are a helpful math assistant.
#         When the user asks about the area of a shape, use the calculate_area tool.
#         Always return a clear, short explanation.
#     '''
# )