#the data model will define how my information will be structured
from datetime import date
from enum import Enum

from pydantic import BaseModel, Field, field_validator


#here im organising my work according to their importance
class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
# also checking completion of tasks

class TaskStatus(str, Enum):
    OPEN = "open"
    DONE = "done"

#my action item fucntion allows me to undesrtand the type of task, who it belongs to, due date and priority of the task
class ActionItem(BaseModel):
    task: str = Field(min_length=1)
    #reaosn of me suing none is to prevent the AI from creating information that doesnt exist
    owner: str | None = None
    due_date: date | None = None
    priority: Priority = Priority.MEDIUM
    status: TaskStatus = TaskStatus.OPEN

    @field_validator("owner", "due_date", mode= "before")
    @classmethod
    def blank_means_missing(cls, value):
        if isinstance(value, str) and value.strip().lower() in {"", "null", "none", "unknown","n/a"}:
            return None
        return value

#this allow me to expect structure of AI response
class NoteAnalysis(BaseModel):
    summary: str
    category: str = "other"
    action_items: list[ActionItem] = Field(
        default_factory=list
    )

