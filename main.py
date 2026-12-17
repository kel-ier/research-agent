import ollama
import json
from tools import search_papers
available_tools = {
    "search_papers":search_papers
}
messages = [
    {"role": "system", "content": """
    You are a research assistant who's goal is to find papers online that match the topic. 
    For each paper, in individual lines provide the title, the date of publishing and then a max 5 line description of the paper, 
    as well as the URL.
    format the output as following:
    Title: 
    Date:
    Description:
    URL:
    no other response is required
    Do not fabricate papers
    use only papers provided by the tool
    do not include any explanation, only the output mentioned above
    /no_think
    """}

]
tools = list(available_tools.values())
while(True):
    messages.append({"role": "user","content":input("Query: ")})
    response = ollama.chat(
        model = "qwen3:4b-instruct",
        messages = messages,
        tools = tools,
        think=False
    )
    messages.append(response.message)
    for call in response.message.tool_calls or []:
        name = call.function.name
        arguments = call.function.arguments

        if name in available_tools:
            result = available_tools[name](**arguments)
            messages.append({
                "role": "tool",
                "tool_name": name,
                "content": json.dumps(result)
            })
    if not response.message.tool_calls:
        break
    response = ollama.chat(
        model = "qwen3:4b-instruct",
        messages=messages,
        think=False,
    )

    print(response.message.content)