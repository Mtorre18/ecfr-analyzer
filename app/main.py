from fastapi import FastAPI, Depends, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from .models import init_db, SessionLocal, AgencyMetric
from .ingest import fetch_agency_data
from fastapi.responses import RedirectResponse

app = FastAPI()

# Mount frontend
app.mount("/ui", StaticFiles(directory="static", html=True), name="static")

@app.get("/")
async def root():
    # Automatically redirect users to the frontend
    return RedirectResponse(url="/ui/index.html")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def on_startup():
    init_db()

@app.post("/api/sync/{agency_slug}")
def trigger_sync(agency_slug: str, background_tasks: BackgroundTasks):
    """Triggers a background download of eCFR data."""
    background_tasks.add_task(fetch_agency_data, agency_slug)
    return {"status": "Sync started", "agency": agency_slug}

@app.get("/api/metrics")
def get_metrics(db: Session = Depends(get_db)):
    """Returns stored analytics for the frontend."""
    return db.query(AgencyMetric).all()