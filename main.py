from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

tavily = TavilyClient()


@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for {query}")
    return tavily.search(query=query)


llm = ChatOpenAI(model="gpt-6.2-sol")
tools = [search]
agent = create_agent(model=llm,tools=tools)


def main():
    print("Hello from langchain-course!")
    # result = agent.invoke({"messages":HumanMessage(content="How is the wheather of Tokyo?")})
    result = agent.invoke({"messages":HumanMessage(content="Search for 3 job postings for an AI engineer using langchain in India and list their details along with Salary offered for the position.")})
    print(result)

if __name__ == "__main__":
    main()
