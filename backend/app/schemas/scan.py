from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import datetime

class ProjectCreate(BaseModel):
    name: str
    target_url: str

class ProjectOut(ProjectCreate):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class ScanRunCreate(BaseModel):
    project_id: int
    waf_vendor: Optional[str] = "OWASP ModSecurity CRS"
    crawl_depth: Optional[int] = 3

class ScanRunOut(BaseModel):
    id: int
    project_id: int
    status: str
    waf_vendor: Optional[str]
    started_at: datetime
    completed_at: Optional[datetime]
    
    class Config:
        from_attributes = True

class ScanFindingOut(BaseModel):
    id: int
    run_id: int
    url: str
    method: str
    status_code: int
    is_waf_block: bool
    waf_rule_id: Optional[str]
    request_headers: Optional[Dict]
    response_headers: Optional[Dict]
    
    class Config:
        from_attributes = True
