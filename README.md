# AgentExp

## Overview
This project is designed to provide a framework for agent-based experiments, integrating technical, sentiment, and fundamental analysis for financial markets.

## System Design

```mermaid
graph TD
    A[User] -->|Query| B(Coordinator)
    B -->|Technical Analysis| C[Tech Expert]
    B -->|Sentiment Analysis| D[Sentiment Expert]
    B -->|Fundamental Analysis| E[Fundamental Expert]
    C -->|Results| B
    D -->|Results| B
    E -->|Results| B
    B -->|Report| A

    %% Tools used by experts
    C -->|Yahoo Finance| F[Stock Data]
    C -->|Indicators| G[SMA, ATR, MACD, BBand, RSI]
    D -->|Tavily Search| H[News & Social Media]
    E -->|Yahoo Finance| I[Financial Statements]
```

## Features
- **Technical Analysis**: Analyze stock trends and patterns.
- **Sentiment Analysis**: Evaluate market sentiment based on news and social media.
- **Fundamental Analysis**: Assess financial health and performance of stocks.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/huangwx8/StockExpertAgent.git
   ```
2. Install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

## Configuration
Create a `.env` file in the root directory with the following variables:

```
GOOGLE_API_KEY=...
TAVILY_API_KEY=...
```

Notes that you should use your own API_KEY. 

## Usage

### Server
Run the main script to start the agent cluster:
```bash
export $(grep -v '^#' .env | xargs)
python start.py
```

### Running Tests
To execute the test suite, run the following command:
```bash
python -m tests.test_service
```

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss the changes.

## Licence
MIT
