from agents import Agent
from typing import Any
from utility import get_model

instructions = f"""
You are a research assistant. Given a search term, you search that term and 
produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 words.
Capture the main points and be succinct. Reply only with the summary.
"""

search_agent = Agent[Any](name="search agent", model = get_model(), instructions=instructions)