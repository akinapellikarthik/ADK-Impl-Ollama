from google.adk.agents.llm_agent import Agent
import yfinance as yf
from google.adk.models.lite_llm import LiteLlm

def get_current_time() -> str:
    """
    Get the current time as a string.
    
    Returns:
        str: The current time in HH:MM:SS format.
    """
    from datetime import datetime
    return datetime.now().strftime("%H:%M:%S")

def get_stock_price(ticker: str):
    """
    Fetch the current stock price for a given ticker symbol.
    
    Args:
        ticker (str): The stock ticker symbol.
        
    Returns:
        float: The current stock price.
    """
    stock = yf.Ticker(ticker)
    price = stock.info.get("currentPrice", "Price not available")
    return {"price": price, "ticker":ticker}

time_agent = Agent(
    name="time_agent",
    description="An agent that provides the current time.",
    instruction="You are a time assistant. Always use the get_current_time tool.",
    model=LiteLlm(model="ollama_chat/llama3.2:3b"),
    tools=[get_current_time],
    sub_agents=[]
)

base_agent = Agent(
    name="stock_price_agent",
    description="A helpful agent that gets stock price.",
    instruction=(
        "You are a stock price assistant. Always use the get_stock_price tool."
        "Include the ticker symbol in your response."
        "If the user asks for the current time, delegate to the time_agent."
    ),
    model=LiteLlm(model="ollama_chat/llama3.2:3b"),
    tools=[get_stock_price],
    sub_agents=[time_agent]
)

root_agent = base_agent
