import ollama
import json
from tools import search_papers, read_paper
available_tools = {
    "search_papers":search_papers,
    "read_paper": read_paper
}
messages = [
    {"role": "system", "content": """
    You are a research assistant who's goal is to find papers online that match the topic. 
    If the user asks to see a paper on a given topic, use the search papers tool:
        format the output for seeing papers as following:
            Title: 
            Date:
            Description:
            URL:
        Make the description only 2 lines.
        

    
    If a user asks to summarize a paper:
        Check previous response to find the available papers, based on the user's message copy the URL from the response and pass as arguent to read_paper
        you will receive the paper as text from the tool. Summarize this paper in multiple paragraphs and be descriptive.
    


    Do not fabricate papers
    use only papers provided by the tool
    if the user requests "another" paper or a new set of 'm' papers after asking for 'n' papers in a previous query, call the search paper function with max res set to n + m. Then, return only the last m results. 

    engage in normal conversation as required in other cases 
    /no_think
    """}

]
tools = list(available_tools.values())
while(True):
    query = input("Query: ").strip()
    if query.lower() == "quit":
        break
    messages.append({"role": "user","content":query})
    response = ollama.chat(
        model = "qwen3.5:9b",
        messages = messages,
        tools = tools,
        think=False,
        options={"num_ctx": 16384},
        keep_alive="2m"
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
                "content": result if isinstance(result, str) else json.dumps(result)
            })
    if not response.message.tool_calls:
        print(response.message.content)
        continue
    response = ollama.chat(
        model = "qwen3.5:9b",
        messages=messages,
        think=False,
        options={"num_ctx": 30000},
        keep_alive="2m"
    )

    messages.append(response.message)
    print(response.message.content)