from sqlalchemy import create_engine, Column, Integer, String, Date, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class AgencyMetric(Base):
    __tablename__ = "agency_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    agency_slug = Column(String, index=True)
    agency_name = Column(String)
    date_processed = Column(Date)
    word_count = Column(Integer)
    restriction_count = Column(Integer) # Custom Metric
    checksum = Column(String) # For detecting changes

# SQLite Setup
DATABASE_URL = "sqlite:///./ecfr.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)