# in graph, first thing you create is a state

# way-1. typed DICT (Most common approach)
from typing import TypedDict

class State(TypedDict):
    topic: str
    summary: str
    score: int


# way-2. Pydantic Model approach (good at data validation and type checking at runtime)
from pydantic import BaseModel, field_validator

class State(BaseModel):
    topic: str
    summary: str = ""
    score: int

    @field_validator
    def score_positive(cls, value):
        if value < 0:
            raise ValueError("Score must be greater than 0")

# way-3. python dataclasses (Standard python dataclass; used rarely)

from dataclasses import dataclass, field

@dataclass
class State:
    topic: str = ""
    summary: str = ""
    messages: list = field(default_factory=list)

# way-4. using langgraph
from langgraph.graph import MessagesState

class State(MessagesState):
    # messages field is already included with add_messages reducer just add your extra fields
    user_name: str
    language: str