
from mcp_client_test import tavily_mcp_search
import asyncio

if __name__ == "__main__":
    query = "Give me info about Gen AI"
    asyncio.run(tavily_mcp_search(query))
