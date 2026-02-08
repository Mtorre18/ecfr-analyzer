# eCFR Regulation Analyzer

A lightweight web application designed to analyze United States Federal Regulations. This tool fetches data from the [eCFR.gov API](https://www.ecfr.gov/), parses it for regulatory density, and visualizes the results to aid in deregulation efforts.

![alt text](image-1.png)
## Features

* **Data Ingestion:** Downloads and parses XML data from the eCFR API.
* **Custom Analytics:** Calculates a **"Restriction Count"** (occurrences of binding terms like *shall, must, prohibited*) to measure actual regulatory burden, alongside standard word counts.
* **Historical Tracking:** Stores snapshots in a server-side SQLite database to track changes over time.
* **Visualization:** Interactive dashboard to compare regulatory density across agencies/titles.

## Tech Stack

* **Backend:** Python (FastAPI)
* **Database:** SQLite (via SQLAlchemy)
* **Parsing:** BeautifulSoup4 & lxml
* **Frontend:** Vanilla JavaScript + Chart.js

## Installation & Setup

1. **Clone the repository** (or unzip the archive):

    cd ecfr-analyzer

2. **Create a virtual environment (optional but recommended):**

    # Windows
    python -m venv .venv
    .venv\Scripts\activate

    # Mac/Linux
    python3 -m venv .venv
    source .venv/bin/activate

3. **Install dependencies:**

    pip install -r requirements.txt

4. **Run the application:**

    uvicorn app.main:app --reload

5. **Access the Dashboard:**
   Open your browser to: **http://127.0.0.1:8000/**

## Methodology: The "Restriction Count"

While standard analysis often relies on **Word Count**, length does not necessarily equate to burden. A long document may simply be descriptive.

To provide actionable insight, this tool calculates a **Regulatory Restriction Count** by scanning for legally binding constraints.
* **Target Terms:** `shall`, `must`, `may not`, `required`, `prohibited`.
* **Goal:** Identify high-density clusters of mandates to prioritize specific agencies for deregulation review.

##  Project Structure

    /ecfr-analyzer
    ├── /app
    │   ├── main.py         
    │   ├── models.py        
    │   ├── ingest.py      
    ├── /static
    │   └── index.html      
    ├── ecfr.db             
    ├── requirements.txt    