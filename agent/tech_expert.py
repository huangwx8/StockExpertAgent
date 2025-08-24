import os
import json
import yfinance as yf
import pandas as pd
from langchain_core.tools import tool  # modern import
from langchain_core.messages import HumanMessage, SystemMessage
from langchain.chat_models import init_chat_model
from langgraph.prebuilt import create_react_agent

from config.agent_config import agent_config
from utils.indicators import SMA, ATR, MACD, BBand, RSI


@tool
def get_stock_data(
    ticker: str,
    interval: str = "1d",
    period: str = "100d"
) -> str:
    """
    Fetch OHLCV stock data from Yahoo Finance and compute indicators.
    Args:
        ticker: Stock ticker symbol (e.g., "TSLA").
        interval: Data frequency (e.g., "1d", "1h").
        period: Length of history (e.g., "100d", "1y").
    Returns:
        Stringified DataFrame with OHLCV data + indicators.
    """
    df = yf.download(ticker, interval=interval, period=period, auto_adjust=True)

    # Add common indicators
    for ma_window in [5, 10, 20, 30, 60, 200]:
        SMA(df, "Close", f"MA{ma_window}", ma_window)
    MACD(df)
    RSI(df)
    ATR(df)
    BBand(df)

    # Clean column names by removing redundant tuple elements
    df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]
    return df.to_json(orient="columns", date_format='iso', indent=4)


class TechExpert:
    """
    A technical expert agent for stock analysis.
    """

    def __init__(self):
        """
        Initialize the technical expert agent.
        """
        model = init_chat_model("gemini-2.5-flash", model_provider="google_genai")
        tools = [get_stock_data]
        self.agent = create_react_agent(model, tools)

    def run(self, query: str) -> str:
        """
        Run the agent with the given query.
        Args:
            query: The input query for the agent.
        Returns:
            The agent's response as a string.
        """
        messages = [
            SystemMessage(agent_config.get("tech_expert", {}).get("prompt", "")),
            HumanMessage(query),
        ]
        response = self.agent.invoke({
            "messages": messages,
        })
        return response["messages"][-1].pretty_repr()
