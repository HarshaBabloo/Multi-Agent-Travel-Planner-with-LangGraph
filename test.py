from Tools.tavily_tool import tavily_search
from Tools.flight_tool import search_flights

#result = tavily_search("Best hotels in India")
result = search_flights("Plan a 7 days Manali trip from Chennai")
print(result)