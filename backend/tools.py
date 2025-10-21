import requests
from xml.etree import ElementTree as ET
import time

def pubmed_search(query, max_results=5, retries=3):
    base_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {
        "db": "pubmed",
        "term": query,
        "retmax": max_results,
        "retmode": "xml"
    }
    headers = {"User-Agent": "MedicalResearchChatbot/1.0 (Contact: no-email-provided)"}
    
    for attempt in range(retries):
        try:
            response = requests.get(base_url, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            root = ET.fromstring(response.content)
            ids = [elem.text for elem in root.findall(".//Id") if elem.text]
            time.sleep(0.5)  # Avoid rate-limiting
            return ids
        except (requests.exceptions.RequestException, ET.ParseError) as e:
            if attempt == retries - 1:
                print(f"Failed to search PubMed after {retries} attempts: {e}")
                return []
            time.sleep(2 ** attempt)  # Exponential backoff
    return []

def pubmed_fetch_details(id_list, retries=3):
    if not id_list:
        return []

    base_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    ids = ",".join(id_list)
    params = {
        "db": "pubmed",
        "id": ids,
        "retmode": "xml"
    }
    headers = {"User-Agent": "MedicalResearchChatbot/1.0 (Contact: no-email-provided)"}

    for attempt in range(retries):
        try:
            response = requests.get(base_url, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            root = ET.fromstring(response.content)
            papers = []
            for article in root.findall(".//PubmedArticle"):
                paper = {}
                article_meta = article.find("MedlineCitation/Article")
                
                # Title extraction
                title_elem = article_meta.find("ArticleTitle") if article_meta else None
                paper['title'] = title_elem.text.strip() if title_elem is not None and title_elem.text else "No Title"

                # Abstract extraction (Handles structured and unstructured abstracts)
                abstract_elem = article_meta.find("Abstract/AbstractText") if article_meta else None
                if abstract_elem is None:
                    # Try to find a list of abstract parts
                    abstract_parts = [a.text for a in article_meta.findall("Abstract/AbstractText") if article_meta and a.text] if article_meta else []
                    paper['abstract'] = "\n".join([p.strip() for p in abstract_parts]).strip() if abstract_parts else "No Abstract"
                else:
                    paper['abstract'] = abstract_elem.text.strip() if abstract_elem.text else "No Abstract"


                # Authors extraction
                authors = []
                if article_meta and article_meta.find("AuthorList"):
                    for author in article_meta.findall("AuthorList/Author"):
                        first = author.find("ForeName")
                        last = author.find("LastName")
                        if first and last and first.text and last.text:
                            authors.append(f"{first.text} {last.text}")
                paper['authors'] = authors if authors else ["Unknown Author"]
                
                # Journal and Year extraction
                journal = article.find("MedlineCitation/Article/Journal") # Use Article/Journal path
                paper['journal'] = journal.find("Title").text if journal and journal.find("Title") else "Unknown Journal"
                
                # Try two common year paths
                year = None
                if journal:
                    year_elem = journal.find("JournalIssue/PubDate/Year") 
                    if year_elem is None:
                        # Fallback for Medline Date
                        date_elem = journal.find("JournalIssue/PubDate/MedlineDate")
                        if date_elem and date_elem.text:
                            year = date_elem.text.split()[0]
                    else:
                        year = year_elem.text
                        
                paper['year'] = year if year else "Unknown Year"
                
                papers.append(paper)
            time.sleep(0.5)
            return papers
        except (requests.exceptions.RequestException, ET.ParseError) as e:
            if attempt == retries - 1:
                print(f"Failed to fetch paper details after {retries} attempts: {e}")
                return []
            time.sleep(2 ** attempt)
    return []