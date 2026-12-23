import pytest
from pydantic import ValidationError

from app.schemas.chat import ChatCompletionRequest


def test_valid_chat_request():
    request = ChatCompletionRequest(
        model="openai/gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": "Hello",
            }
        ],
    )

    assert request.model == "openai/gpt-4o-mini"
    assert request.temperature == 0.7
    assert request.max_tokens == 500
    assert request.stream is False


def test_empty_messages():
    with pytest.raises(ValidationError):
        ChatCompletionRequest(
            model="openai/gpt-4o-mini",
            messages=[],
        )


def test_invalid_role():
    with pytest.raises(ValidationError):
        ChatCompletionRequest(
            model="openai/gpt-4o-mini",
            messages=[
                {
                    "role": "invalid",
                    "content": "Hello",
                }
            ],
        )


def test_invalid_temperature():
    with pytest.raises(ValidationError):
        ChatCompletionRequest(
            model="openai/gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": "Hello",
                }
            ],
            temperature=3.0,
        )


def test_streaming_not_supported():
    with pytest.raises(ValidationError):
        ChatCompletionRequest(
            model="openai/gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": "Hello",
                }
            ],
            stream=True,
        )
