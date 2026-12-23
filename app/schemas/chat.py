from typing import Literal

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]

    content: str = Field(
        min_length=1,
        max_length=50000,
    )


class ChatCompletionRequest(BaseModel):
    model: str = Field(
        min_length=1,
        max_length=200,
    )

    messages: list[ChatMessage] = Field(
        min_length=1,
        max_length=100,
    )

    temperature: float = Field(
        default=0.7,
        ge=0,
        le=2,
    )

    max_tokens: int = Field(
        default=500,
        ge=1,
        le=4096,
    )

    stream: Literal[False] = False


class Usage(BaseModel):
    prompt_tokens: int = Field(ge=0)
    completion_tokens: int = Field(ge=0)
    total_tokens: int = Field(ge=0)


class ChatChoice(BaseModel):
    index: int
    message: ChatMessage
    finish_reason: str | None = None


class ChatCompletionResponse(BaseModel):
    id: str
    object: Literal["chat.completion"] = "chat.completion"
    created: int
    model: str
    choices: list[ChatChoice]
    usage: Usage | None = None
