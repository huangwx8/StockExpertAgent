from agent.fundamental_expert import get_stock_profile
from agent.tech_expert import get_stock_data

if __name__ == "__main__":
    # Prompt the user to enter a stock ticker symbol
    ticker_input = input("Please enter a stock ticker symbol (e.g., MSFT, GOOGL, TSLA): ")
    if ticker_input:
        stock_profile = get_stock_profile(ticker_input)
        print(stock_profile)
        # stock_data = get_stock_data(ticker_input)
        # print(stock_data)
    else:
        print("No ticker symbol entered. Exiting.")
