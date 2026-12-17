import arxiv

client = arxiv.Client()

def search_papers(query :str, max_res : int = 5)->(list):
    """
    Search arXiv for academic research papers.

    Args:
        query: The research topic or search keywords.
        max_results: Maximum number of papers to return, from 1 to 10.
    """
    search = arxiv.Search(
        query = query,
        max_results=max(1,max_res),
        sort_by=arxiv.SortCriterion.Relevance 
    )
    papers = []
    for paper in client.results(search):
        papers.append({
            "title":paper.title,
            "authors": [author.name for author in paper.authors],
            "abstract": paper.summary,
            "published": str(paper.published.date()),
            "url": paper.entry_id
        })
    return papers

def read_paper(url: str) -> str:
    """
    Retrieve the full text of an arXiv paper for summarisation. Use when asked to summarize a paper.

    Args:
        url: The arXiv URL of the paper.
    """
    import requests
    from io import BytesIO
    from pypdf import PdfReader

    pdf_url = url.replace("/abs/", "/pdf/")

    response = requests.get(pdf_url, timeout=30)
    response.raise_for_status()

    reader = PdfReader(BytesIO(response.content))

    text = ""
    for page in reader.pages:
        text += (page.extract_text() or "") + "\n"

    return text