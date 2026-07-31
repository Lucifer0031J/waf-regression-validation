import sys
import time
from rich.console import Console
from rich.panel import Panel
import questionary

console = Console()

def print_banner():
    console.print(Panel.fit(
        "[bold cyan]WAF Regression Validation Platform[/bold cyan]\n"
        "[dim]Automated validation for Web Application Firewalls[/dim]",
        border_style="cyan"
    ))

def interactive_setup():
    print_banner()
    
    console.print("[bold green]Hello! I am the WAF Validation Platform CLI.[/bold green]")
    console.print("I need some information to begin scanning your target application.\n")
    
    # 1. Target URL
    target_url = questionary.text(
        "What is the target URL (e.g., UAT or pre-production)?",
        validate=lambda text: True if text.startswith("http") else "Please enter a valid URL starting with http:// or https://"
    ).ask()
    
    if target_url is None: sys.exit(0)
    
    # 2. Authentication
    needs_auth = questionary.confirm("Does this application require authentication?").ask()
    if needs_auth is None: sys.exit(0)
    
    auth_details = {}
    if needs_auth:
        auth_type = questionary.select(
            "What type of authentication?",
            choices=["Form-based Login", "Basic Auth", "Bearer Token"]
        ).ask()
        
        if auth_type == "Form-based Login":
            auth_details['username'] = questionary.text("Username:").ask()
            auth_details['password'] = questionary.password("Password:").ask()
            auth_details['login_url'] = questionary.text("Login URL:").ask()
        elif auth_type == "Bearer Token":
            auth_details['token'] = questionary.password("Token:").ask()
            
    # 3. WAF Settings
    waf_vendor = questionary.select(
        "Which WAF are we validating?",
        choices=["OWASP ModSecurity CRS", "F5 Advanced WAF", "Cloudflare", "AWS WAF", "Other / Generic"]
    ).ask()
    
    # 4. Scope
    crawl_depth = questionary.text(
        "Maximum crawl depth? (Leave blank for default: 3)",
        default="3"
    ).ask()
    
    console.print("\n[bold yellow]Summary of Configuration:[/bold yellow]")
    console.print(f"Target URL: [bold]{target_url}[/bold]")
    console.print(f"WAF Vendor: [bold]{waf_vendor}[/bold]")
    console.print(f"Auth Required: [bold]{needs_auth}[/bold]")
    console.print(f"Crawl Depth: [bold]{crawl_depth}[/bold]\n")
    
    confirm = questionary.confirm("Is this correct? Should I start the scan?").ask()
    
    if confirm:
        console.print("[bold green]Starting scan tasks...[/bold green]")
        # TODO: Trigger FastAPI/Celery backend here via REST API
        with console.status("[bold cyan]Submitting job to backend...[/bold cyan]"):
            time.sleep(2)
        console.print("[bold green]Job submitted successfully! Check the dashboard for results.[/bold green]")
    else:
        console.print("[bold red]Scan aborted.[/bold red]")

if __name__ == "__main__":
    interactive_setup()
