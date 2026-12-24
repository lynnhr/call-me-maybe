"""Describe the shape that the input data must have."""

from pydantic import BaseModel


class TypeInfo(BaseModel):
    """The type of one parameter or return value."""

    type: str


class FunctionDefinition(BaseModel):
    """One function that the AI can choose."""

    name: str
    description: str
    parameters: dict[str, TypeInfo]
    returns: TypeInfo


class Prompt(BaseModel):
    """One sentence to turn into a function call."""

    prompt: str