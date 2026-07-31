from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.scan import ScanProject, ScanRun, ScanFinding
from app.schemas.scan import ProjectCreate, ProjectOut, ScanRunCreate, ScanRunOut, ScanFindingOut
from app.worker.tasks import start_scan_task

router = APIRouter()

@router.post("/projects", response_model=ProjectOut)
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    db_project = ScanProject(name=project.name, target_url=project.target_url)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

@router.get("/projects", response_model=List[ProjectOut])
def list_projects(db: Session = Depends(get_db)):
    return db.query(ScanProject).all()

@router.post("/runs", response_model=ScanRunOut)
def start_scan_run(run: ScanRunCreate, db: Session = Depends(get_db)):
    db_project = db.query(ScanProject).filter(ScanProject.id == run.project_id).first()
    if not db_project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    db_run = ScanRun(project_id=run.project_id, waf_vendor=run.waf_vendor)
    db.add(db_run)
    db.commit()
    db.refresh(db_run)
    
    # Trigger Celery task
    start_scan_task.delay(db_run.id, db_project.target_url)
    
    return db_run

@router.get("/runs/{run_id}", response_model=ScanRunOut)
def get_run_status(run_id: int, db: Session = Depends(get_db)):
    run = db.query(ScanRun).filter(ScanRun.id == run_id).first()
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    return run

@router.get("/runs/{run_id}/findings", response_model=List[ScanFindingOut])
def get_run_findings(run_id: int, db: Session = Depends(get_db)):
    findings = db.query(ScanFinding).filter(ScanFinding.run_id == run_id).all()
    return findings
