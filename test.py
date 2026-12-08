
from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

res = search_flights("Plan me a 4 day usa trip from india")
## res = tavily_search("Best Hotels in India")
print(res)