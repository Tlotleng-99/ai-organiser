
import pytest

from organiser.llm import client, model


def test_groq_client_is_configured():
    """Check that the Groq client is initialized."""
    assert client is not None


def test_groq_model_is_configured():
    """Check that an AI model has been configured."""
    assert model is not None
    assert isinstance(model, str)
    assert len(model) > 0


def test_groq_model_has_expected_value():
    """Check that the configured model matches our environment."""
    assert model == "llama-3.3-70b-versatile"
