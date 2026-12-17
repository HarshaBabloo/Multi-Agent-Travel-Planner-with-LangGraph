import asyncio
# from mcp_client_test import get_all_tools, tavily_mcp_search
from mcp_client_test import get_all_tools



if __name__ == "__main__":
    asyncio.run(get_all_tools())





# from Tools.tavily_tool import tavily_search
# from Tools.flight_tool import search_flights
# from backend import run_travel_agent

# #result = tavily_search("Best hotels in India")
# #result = search_flights("Plan a 7 days Manali trip from Chennai")
# user_input = input("Enter your travel query: ")

# response = run_travel_agent(
#     user_input = user_input,
#     thread_id = "test_user"
# )

# print("n\FINAL RESPONESE:\n")
# print(response)