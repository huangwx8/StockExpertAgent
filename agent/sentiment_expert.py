from langchain_core.messages import HumanMessage, SystemMessage
from langchain.chat_models import init_chat_model
from langchain_tavily import TavilySearch
from langgraph.prebuilt import create_react_agent

from config.agent_config import agent_config


class SentimentExpert:
    """
    A sentiment analysis agent for financial markets.
    """

    def __init__(self):
        """
        Initialize the sentiment expert agent.
        """
        self.model = init_chat_model("gemini-2.5-flash", model_provider="google_genai")
        self.search = TavilySearch(max_results=10)
        self.tools = [self.search]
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
            SystemMessage(agent_config.get("sentiment_expert", {}).get("prompt", "")),
            HumanMessage(query),
        ]
        response = self.agent.invoke({"messages": messages})
        return response["messages"][-1].pretty_repr()
