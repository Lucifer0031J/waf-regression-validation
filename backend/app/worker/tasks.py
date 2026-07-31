import asyncio
from datetime import datetime
from app.worker.celery_app import celery_app
from app.core.database import SessionLocal
from app.models.scan import ScanRun, ScanFinding
from app.services.crawler import WAFCrawler

def run_async(coro):
    """Helper to run async code in a sync celery task."""
    loop = asyncio.get_event_loop()
    return loop.run_until_complete(coro)

@celery_app.task(bind=True)
def start_scan_task(self, run_id: int, target_url: str):
    db = SessionLocal()
    try:
        run = db.query(ScanRun).filter(ScanRun.id == run_id).first()
        if not run:
            return
            
        run.status = "RUNNING"
        db.commit()
        
        print(f"Starting Playwright scan for {target_url} (Run: {run_id})")
        
        crawler = WAFCrawler(target_url, run_id)
        findings = run_async(crawler.run())
        
        # Save findings
        for f in findings:
            finding = ScanFinding(
                run_id=run_id,
                url=f["url"],
                method=f["method"],
                status_code=f["status_code"],
                is_waf_block=f["is_waf_block"],
                waf_rule_id=f["waf_rule_id"],
                request_headers=f["request_headers"],
                response_headers=f["response_headers"]
            )
            db.add(finding)
            
        run.status = "COMPLETED"
        run.completed_at = datetime.utcnow()
        db.commit()
        
        return {"status": "success", "findings_count": len(findings)}
        
    except Exception as e:
        db.rollback()
        run = db.query(ScanRun).filter(ScanRun.id == run_id).first()
        if run:
            run.status = "FAILED"
            run.completed_at = datetime.utcnow()
            db.commit()
        raise e
    finally:
        db.close()
