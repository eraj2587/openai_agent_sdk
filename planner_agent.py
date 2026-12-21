from pydantic import BaseModel, Field
from utility import get_model
from agents import Agent
from typing import Any

HOW_MANY_SEARCHES = 3
instructions = f"""
You are a research assistant. Given a user query, come up with a set of web searches
to perform to best answer the query. Output {HOW_MANY_SEARCHES} terms to query for.
"""

class WebSearchItem(BaseModel):
    reason: str = Field(description= "Your reasoning for why this search is important to the query.")
    query: str = Field(description="The search term to use for the web search.")

class WebSearchPlan(BaseModel):
    searches : list[WebSearchItem] = Field (description="A list of web searches to perform to best answer the query.")

planner_agent = Agent[Any](name="planner", instructions=instructions, model= get_model(), output_type=WebSearchPlan)
