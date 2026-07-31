# WAF Regression Validation Platform

An enterprise-grade DevSecOps platform built to automate the validation of Web Application Firewall (WAF) and OWASP Core Rule Set (CRS) configurations. It ensures that deploying new WAF rules does not introduce functional regressions or block legitimate user traffic before reaching production.

## 🚀 Features

- **Automated Discovery**: Crawls applications to discover endpoints, pages, forms, and APIs.
- **WAF Block Detection**: Observes network traffic and intelligently flags blocked requests (e.g., HTTP 403, Cloudflare/ModSecurity headers).
- **Interactive CLI**: "Self-Aware" setup tool to quickly configure target URLs, WAF vendors, and authentication.
- **Premium Dashboard**: Executive and Developer views utilizing a custom-built, modern glassmorphism UI.
- **Asynchronous Execution**: Powered by Celery and Redis to handle deep crawls via Playwright.

## 🛠️ Architecture

- **Backend API**: Python, FastAPI
- **Database**: PostgreSQL (SQLAlchemy models)
- **Task Queue**: Celery with Redis broker
- **Automation Engine**: Playwright (Python)
- **Frontend Dashboard**: Vanilla JS, HTML, CSS (Glassmorphism design)
- **Infrastructure**: Docker Compose

## 📦 Getting Started

### Prerequisites
- Docker and Docker Compose
- Python 3.11+ (for running the CLI)

### Running the Platform

1. **Start the Infrastructure**
   ```bash
   docker-compose up -d --build
   ```
   *This starts the PostgreSQL database, Redis, FastAPI backend (port 8000), and the Celery worker.*

2. **Run the Interactive CLI**
   Install the CLI dependencies:
   ```bash
   cd cli
   pip install -r ../backend/requirements.txt
   ```
   Start the interactive setup:
   ```bash
   python main.py
   ```

3. **Access the Dashboard**
   Open `frontend/index.html` in any modern web browser to view the beautiful executive summary and detailed rule trigger reports.

## 🧪 Testing and Validation

The crawler (Playwright) will navigate through the target application. Any network interceptions resulting in `403` Forbidden responses or matching specific WAF vendor heuristics will be logged and presented on the frontend dashboard. 

## 🛡️ Target Vendors Supported Out of the Box
- OWASP ModSecurity CRS
- Cloudflare WAF
- F5 Advanced WAF
- AWS WAF
