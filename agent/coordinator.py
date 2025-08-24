from langchain_core.messages import HumanMessage, SystemMessage
from langchain.chat_models import init_chat_model
from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool

from config.agent_config import agent_config
from service.protocol import (
    do_analyze_technical,
    do_analyze_sentiment,
    do_analyze_fundamental
)


@tool
def call_technical_expert(query):
    """
    Call the technical analysis expert function and return the technical analysis results.

    Args:
        query (str): User input query (e.g., stock ticker).

    Returns:
        dict: Technical analysis results.
    """
    return do_analyze_technical(query)


@tool
def call_sentiment_expert(query):
    """
    Call the sentiment analysis expert function and return the market sentiment analysis results.

    Args:
        query (str): User input query (e.g., stock ticker).

    Returns:
        dict: Sentiment analysis results.
    """
    return do_analyze_sentiment(query)


@tool
def call_fundamental_expert(query):
    """
    Call the fundamental analysis expert function and return the fundamental analysis results.

    Args:
        query (str): User input query (e.g., stock ticker).

    Returns:
        dict: Fundamental analysis results.
    """
    return do_analyze_fundamental(query)


class CoordinatorAgent:
    """
    Coordinator agent for financial markets, integrating technical, sentiment, and fundamental analysis.
    """

    def __init__(self):
        """
        Initialize the coordinator agent.
        """
        self.model = init_chat_model("gemini-2.5-flash", model_provider="google_genai")
        self.tools = [call_sentiment_expert, call_fundamental_expert, call_technical_expert]
        self.agent = create_react_agent(self.model, self.tools)

    def run(self, query: str) -> str:
        """
        Run the agent with the given query.
        Args:
            query: The input query for the agent (e.g., stock ticker).
        Returns:
            The agent's response as a string.
        """
        messages = [
            SystemMessage(agent_config.get("coordinator", {}).get("prompt", "")),
            HumanMessage(query),
        ]
        response = self.agent.invoke({"messages": messages})
        return response["messages"][-1].pretty_repr()
