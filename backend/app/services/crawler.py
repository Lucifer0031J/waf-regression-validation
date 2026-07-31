import asyncio
from playwright.async_api import async_playwright, Response, Request
from urllib.parse import urljoin, urlparse
import json

class WAFCrawler:
    def __init__(self, target_url: str, run_id: int):
        self.target_url = target_url
        self.run_id = run_id
        self.visited = set()
        self.findings = []
        self.base_domain = urlparse(target_url).netloc
        
    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(ignore_https_errors=True)
            page = await context.new_page()
            
            # Setup network interception to catch WAF blocks
            page.on("response", self.handle_response)
            
            await self.crawl(page, self.target_url, depth=0, max_depth=2)
            
            await browser.close()
            return self.findings

    async def crawl(self, page, url: str, depth: int, max_depth: int):
        if depth > max_depth or url in self.visited:
            return
            
        self.visited.add(url)
        print(f"Crawling: {url} (Depth: {depth})")
        
        try:
            await page.goto(url, wait_until="networkidle")
            
            # Extract links
            links = await page.evaluate('''() => {
                return Array.from(document.querySelectorAll('a')).map(a => a.href);
            }''')
            
            # Find forms and interact (simplified for now)
            forms = await page.locator("form").count()
            if forms > 0:
                print(f"Found {forms} forms on {url}")
                # We could add form fuzzing logic here to trigger WAF
                
            for link in links:
                if link and urlparse(link).netloc == self.base_domain:
                    # Clean up fragment
                    clean_link = link.split('#')[0]
                    if clean_link not in self.visited:
                        await self.crawl(page, clean_link, depth + 1, max_depth)
                        
        except Exception as e:
            print(f"Error crawling {url}: {str(e)}")

    async def handle_response(self, response: Response):
        request = response.request
        
        # We are mainly interested in 403s or specific WAF headers
        if response.status in [403, 406]:
            headers = await response.all_headers()
            req_headers = await request.all_headers()
            
            # Basic heuristic for WAF block
            is_waf = True # Assuming 403 in testing is a WAF block
            
            # Check for specific ModSecurity or Cloudflare headers
            waf_rule_id = None
            if 'cf-ray' in headers:
                waf_rule_id = "Cloudflare WAF"
            
            finding = {
                "url": request.url,
                "method": request.method,
                "status_code": response.status,
                "is_waf_block": is_waf,
                "waf_rule_id": waf_rule_id,
                "request_headers": req_headers,
                "response_headers": headers
            }
            self.findings.append(finding)
            print(f"[WAF BLOCK DETECTED] {request.method} {request.url} -> {response.status}")
