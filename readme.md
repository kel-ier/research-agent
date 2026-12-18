Research Agent
Search arXiv from the terminal, pick a paper from the results, and ask for a summary based on the full PDF. The agent runs Qwen3.5 9B locally through Ollama. It needs internet access to search arXiv and fetch papers.
Example session
Enter each query after the previous response appears.
Query: Find three papers on GPU scheduling for deep learning.
Query: Summarize the second paper.
Query: What scheduling problem did the authors address?
Query: quit
You can also start with a specific paper.
Query: Summarize https://arxiv.org/abs/1406.0821v1

Current features
- Paper search. Search arXiv by topic or title. Results are ranked by relevance, with five papers by default. The agent presents each paper's title, submission date, short description, and arXiv link.
- PDF summaries. The agent fetches the selected paper, extracts text from each page with pypdf, and uses that text to generate a multi-paragraph summary. The PDF stays in memory.
- Follow-up questions. Refer to a paper by its position in the results, ask for more papers on the same topic, or ask about a method described in a paper you just read.
- Local inference. Ollama handles tool selection and response generation. Python executes the requested functions and returns their results to the model.

How it works
main.py keeps the conversation history and registers two functions from tools.py.
Tool	What it returns
search_papers(query, max_res=5)	Titles, authors, abstracts, submission dates, and arXiv URLs
read_paper(url)	Text extracted from the PDF at the supplied arXiv link


For each query, the model can answer directly or request one or more tools. Python runs those calls, adds the results to the conversation, and asks the model to write the final response. The final call has no tools available, so use separate turns to search for papers and then read one.

The current configuration in main.py uses qwen3.5:9b for both calls.


Current limits
- Conversation history lasts until you exit. The agent keeps extracted text in that history, so a long PDF or several papers can exceed the context window. For a shorter follow-up session, restart the agent and supply the paper's URL directly.
- PDF extraction reads selectable text. Scanned pages, figures, equations, and complex tables may be missing or incomplete. Check important claims and numbers against the original paper.
- If a follow-up selects the wrong paper, paste its arXiv URL. Use trusted links only, since the reader fetches the URL supplied to it.