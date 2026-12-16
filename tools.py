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
    return papers;


if __name__ == "__main__":
    results = search_papers("GPU scheduling", 3)

    for paper in results:
        print(paper["title"])
        print(paper["published"])
        print(paper["url"])
        print()
