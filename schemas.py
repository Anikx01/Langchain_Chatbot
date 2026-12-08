from pydantic import BaseModel, Field
from typing import Literal, List


class RouteQuery(BaseModel):
    category: Literal["programming", "math", "general"] = Field(
        description="The category that best matches the user's question."
    )


class ChatResponse(BaseModel):
    category: Literal["programming", "math", "general"] = Field(
        description="The detected category of the question (programming, math, or general)."
    )
    answer: str = Field(description="The main detailed answer to the user's question.")
    summary: str = Field(description="A concise 1-2 sentence summary of the answer.")
    keywords: List[str] = Field(description="A list of 3 to 5 relevant keywords.")
    confidence: Literal["High", "Medium", "Low"] = Field(
        description="Confidence level of the response: High, Medium, or Low."
    )
