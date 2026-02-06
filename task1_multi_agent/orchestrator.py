from langchain_core.messages import HumanMessage

from agents import build_data_collector_agent, build_analyst_agent


# Build the two agents once
data_collector = build_data_collector_agent()
analyst = build_analyst_agent()


def run_orchestrator(company_name: str) -> str:
    """
    Simple orchestrator without LangGraph:
    1) Start a message history with the user's request (company name).
    2) Call the Data Collector agent.
    3) Append its output to the history.
    4) Call the Analyst agent.
    5) Return the Analyst's final text.
    """
    # Step 1: initial user message
    messages = [HumanMessage(content=company_name)]

    # Step 2: Data Collector
    data_collector_response = data_collector(messages)
    messages.append(data_collector_response)

    # Step 3: Analyst
    analyst_response = analyst(messages)
    messages.append(analyst_response)

    # Step 4: return final analysis text
    return analyst_response.content
