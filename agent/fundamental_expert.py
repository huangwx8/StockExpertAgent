import json
import yfinance as yf
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
from langchain.chat_models import init_chat_model
from langgraph.prebuilt import create_react_agent

from config.agent_config import agent_config


@tool
def get_stock_profile(ticker_symbol: str) -> str:
    """
    Fetches and returns the stock profile and historical financial statements for a given ticker symbol as a JSON-compatible dictionary.

    Args:
        ticker_symbol (str): The stock ticker symbol (e.g., 'AAPL' for Apple).

    Returns:
        str: A JSON string containing company profile and financial data.
    """
    try:
        # Create a Ticker object for the given symbol
        stock = yf.Ticker(ticker_symbol)

        # Initialize the result dictionary
        result = {
            "company_profile": {},
            "annual_income_statement": {},
            "quarterly_income_statement": {}
        }

        # --- Fetch Company Profile Data ---
        info = stock.info

        if not info.get('longName'):
            return f"Could not find data for the ticker '{ticker_symbol}'. It may be an invalid symbol."

        result["company_profile"]["company_name"] = info.get('longName', 'N/A')
        result["company_profile"]["sector"] = info.get('sector', 'N/A')
        result["company_profile"]["industry"] = info.get('industry', 'N/A')
        result["company_profile"]["country"] = info.get('country', 'N/A')
        result["company_profile"]["website"] = info.get('website', 'N/A')
        result["company_profile"]["full_time_employees"] = info.get('fullTimeEmployees', 'N/A')
        result["company_profile"]["business_summary"] = info.get('longBusinessSummary', 'No summary available.')

        # --- Fetch Historical Financial Data ---
        annual_financials = stock.income_stmt
        if not annual_financials.empty:
            result["annual_income_statement"] = json.loads(annual_financials.T.to_json(orient="columns", date_format='iso'))

        quarterly_financials = stock.quarterly_income_stmt
        if not quarterly_financials.empty:
            result["quarterly_income_statement"] = json.loads(quarterly_financials.T.to_json(orient="columns", date_format='iso'))

        result["financials"] = json.loads(stock.get_financials().T.to_json(orient="columns", date_format='iso'))
        result["balance_sheet"] = json.loads(stock.get_balance_sheet().T.to_json(orient="columns", date_format='iso'))

        hist = stock.history(period="5y", interval="3mo")
        quarterly_prices = hist["Close"]
        result["prices"] = {str(k): v for k, v in quarterly_prices.to_dict().items()}

        return json.dumps(result, indent=4, ensure_ascii=False)

    except Exception as e:
        return f"An error occurred: {e}"


class FundamentalExpert:
    """
    A fundamental expert agent for stock analysis.
    """

    def __init__(self):
        """
        Initialize the fundamental expert agent.
        """
        model = init_chat_model("gemini-2.5-flash", model_provider="google_genai")
        tools = [get_stock_profile]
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
            SystemMessage(agent_config.get("fundamental_expert", {}).get("prompt", "")),
            HumanMessage(query),
        ]
        response = self.agent.invoke({
            "messages": messages,
        })
        return response["messages"][-1].pretty_repr()