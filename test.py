
from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
from backend import run_travel_agent

query = input("Enter Your next Trip: ")

res = run_travel_agent(
    user_input= query,
    thread_id="abc123"
)

print("\n FINAL RESPONSE: \n")
print(res["answer"])

