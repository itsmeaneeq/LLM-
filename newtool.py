from langchain_community.tools import DuckDuckGoSearchRun
search=DuckDuckGoSearchRun()
result = search.invoke("who is aneeq?")
print(result)