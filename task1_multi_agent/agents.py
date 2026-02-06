import os
from typing import Dict, Any

from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, AIMessage

from dummy_data import DUMMY_COMPANY_DATA

@tool("fetch_company_data", return_direct=False)
def fetch_company_data_tool(company_name: str) -> Dict[str, Any]:
    """
    Fetches latest company news and stock information.
    Uses dummy data; extends to real APIs if needed.
    """
    company_name = company_name.strip()
    if company_name in DUMMY_COMPANY_DATA:
        return {"company": company_name, **DUMMY_COMPANY_DATA[company_name]}
    return {
        "company": company_name,
        "news": [
            f"No real data found for {company_name}, returning synthetic news item."
        ],
        "stock": {
            "ticker": company_name[:4].upper(),
            "price": 100.0,
            "change_percent": 0.0,
            "volume": 0
        }
    }


def build_data_collector_agent():
    """
    Agent 1: Data Collector.
    Takes the user's company name and returns an AIMessage with raw_data.
    """
    def agent(messages):
        last = messages[-1]
        if isinstance(last, HumanMessage):
            company = last.content
        else:
            company = "OpenAI"
        tool_result = fetch_company_data_tool.run(company)
        content = f"Collected raw data for {company}: {tool_result}"
        return AIMessage(content=content, additional_kwargs={"raw_data": tool_result})

    return agent


def build_analyst_agent():
    """
    Agent 2: Analyst (offline version, no external API).

    Instead of calling an LLM, this agent builds a simple analysis
    string using the raw_data dictionary from the Data Collector.
    """

    def agent(messages):
        # Find the last AI message (from data collector)
        from langchain_core.messages import AIMessage

        last_ai = [m for m in reversed(messages) if isinstance(m, AIMessage)][0]
        raw_data = last_ai.additional_kwargs.get("raw_data", {})

        company = raw_data.get("company", "Unknown Company")
        news_list = raw_data.get("news", [])
        stock = raw_data.get("stock", {})
        ticker = stock.get("ticker", "N/A")
        price = stock.get("price", "N/A")
        change = stock.get("change_percent", "N/A")
        volume = stock.get("volume", "N/A")

        # Build a simple text report without any LLM
        summary_lines = []

        summary_lines.append(f"Company: {company} ({ticker})")
        summary_lines.append(f"Current price: {price}, daily change: {change}%, volume: {volume}")
        summary_lines.append("")

        summary_lines.append("Recent news:")
        if news_list:
            for i, item in enumerate(news_list, start=1):
                summary_lines.append(f"- {i}. {item}")
        else:
            summary_lines.append("- No news available.")

        summary_lines.append("")
        summary_lines.append("Key insights (simple heuristic):")
        summary_lines.append("- This is a dummy analysis generated without an external AI model.")
        if isinstance(change, (int, float)):
            if change > 0:
                summary_lines.append("- The stock has moved up recently, which may indicate positive sentiment.")
            elif change < 0:
                summary_lines.append("- The stock has moved down recently, which may indicate some concerns.")
            else:
                summary_lines.append("- The stock price is flat for the day.")
        else:
            summary_lines.append("- Price change data is not numeric, so no trend is inferred.")

        summary_lines.append("")
        summary_lines.append("Potential risks (simple heuristic):")
        summary_lines.append("- This analysis is based on limited dummy data and may miss important information.")
        summary_lines.append("- Market conditions and company performance can change quickly.")
        summary_lines.append("- Always cross‑check with real financial sources before making decisions.")

        report_text = "\n".join(summary_lines)

        from langchain_core.messages import AIMessage
        return AIMessage(content=report_text, additional_kwargs={"company_data": raw_data})

    return agent


    def agent(messages):
        # Find the last AI message (from data collector)
        last_ai = [m for m in reversed(messages) if isinstance(m, AIMessage)][0]
        raw_data = last_ai.additional_kwargs.get("raw_data", {})

        prompt = (
            "You are a financial analyst. Given the following company data "
            "(news + stock performance), generate:\n"
            "1) A concise market summary\n"
            "2) 3–5 key insights\n"
            "3) 3 potential risk factors\n\n"
            f"Data:\n{raw_data}"
        )
        response = llm.invoke(prompt)
        return AIMessage(content=response.content, additional_kwargs={"company_data": raw_data})

    return agent
