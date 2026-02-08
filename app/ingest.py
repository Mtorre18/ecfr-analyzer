import requests
import hashlib
from bs4 import BeautifulSoup
from datetime import date
from .models import SessionLocal, AgencyMetric

# Custom Metric: Words that imply legal obligation
RESTRICTION_TERMS = ['shall', 'must', 'may not', 'required', 'prohibited']

def fetch_agency_data(agency_slug: str):
    """
    Fetches the latest XML for a specific agency/title.
    Note: Real eCFR mapping is complex (Agencies <-> Titles). 
    For this demo, we assume we are analyzing specific Titles.
    """
    # Example: Fetching Title 1 (General Provisions) for demo purposes
    # In a full app, you would map Agency -> Title references via the /agencies.json endpoint
    url = "https://www.ecfr.gov/api/versioner/v1/full/2024-02-01/title-1.xml"
    
    response = requests.get(url)
    if response.status_code != 200:
        return None
    
    content = response.content
    soup = BeautifulSoup(content, "xml")
    text = soup.get_text()
    
    # 1. Word Count
    words = text.split()
    word_count = len(words)
    
    # 2. Custom Metric: Restriction Count
    restriction_count = sum(text.lower().count(term) for term in RESTRICTION_TERMS)
    
    # 3. Checksum (MD5 of the content)
    checksum = hashlib.md5(content).hexdigest()
    
    # Save to DB
    db = SessionLocal()
    metric = AgencyMetric(
        agency_slug=agency_slug,
        agency_name="General Provisions (Demo)",
        date_processed=date.today(),
        word_count=word_count,
        restriction_count=restriction_count,
        checksum=checksum
    )
    db.add(metric)
    db.commit()
    db.close()
    
    return metric