from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.sql import func
from app.core.database import Base

class ScanProject(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    target_url = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ScanRun(Base):
    __tablename__ = "scan_runs"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    status = Column(String, default="PENDING") # PENDING, RUNNING, COMPLETED, FAILED
    waf_vendor = Column(String, nullable=True)
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)

class ScanFinding(Base):
    __tablename__ = "scan_findings"
    
    id = Column(Integer, primary_key=True, index=True)
    run_id = Column(Integer, ForeignKey("scan_runs.id"))
    url = Column(String)
    method = Column(String)
    status_code = Column(Integer)
    is_waf_block = Column(Boolean, default=False)
    waf_rule_id = Column(String, nullable=True)
    request_headers = Column(JSON)
    response_headers = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
