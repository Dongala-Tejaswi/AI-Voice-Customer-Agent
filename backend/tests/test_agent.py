# backend/tests/test_agent.py

from agents.voice_agent import VoiceAgent


agent = VoiceAgent()


def test_general():

    response = agent.chat("Hello")

    assert response is not None


def test_order():

    response = agent.chat("Check order ORD1001")

    assert response is not None


def test_faq():

    response = agent.chat("What is your refund policy?")

    assert response is not None