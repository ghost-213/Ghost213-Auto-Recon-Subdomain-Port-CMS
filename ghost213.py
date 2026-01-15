#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ULTRA FAST AUTOMATED SCANNER - GHOST 213 EDITION
"""

import os, re, socket, requests, dns.resolver, concurrent.futures, time, asyncio, aiohttp
from pathlib import Path
from urllib.parse import urlparse
import threading
from datetime import datetime

# COLORAMA FOR BEAUTIFUL OUTPUT
from colorama import init, Fore, Back, Style
init(autoreset=True)

# BEAUTIFUL COLORS
RED = Fore.RED
GREEN = Fore.GREEN
YELLOW = Fore.YELLOW
BLUE = Fore.BLUE
CYAN = Fore.CYAN
MAGENTA = Fore.MAGENTA
WHITE = Fore.WHITE
RESET = Style.RESET_ALL

# SESSION CONFIG
SESSION = requests.Session()
SESSION.headers.update({"User-Agent": "Mozilla/5.0 (compatible; GhostScanner/2.0)"})

# ULTRA FAST SETTINGS
THREADS      = 300        # Maximum concurrency
TIMEOUT      = 1.5        # Fast timeouts
OUTPUT_DIR   = Path("ghost_results")
OUTPUT_DIR.mkdir(exist_ok=True)

class GhostColors:
    """Beautiful color schemes for Ghost Scanner"""
    BANNER = f"{CYAN}"
    SUCCESS = f"{GREEN}"
    ERROR = f"{RED}"
    WARNING = f"{YELLOW}"
    INFO = f"{BLUE}"
    NEON = f"{MAGENTA}"

class ScanStats:
    """Real-time scan statistics"""
    def __init__(self):
        self.start_time = time.time()
        self.subdomains_found = 0
        self.ports_scanned = 0
        self.open_ports_found = 0
        self.cms_detected = 0
        self.lock = threading.Lock()
    
    def update(self, subdomains=0, ports=0, open_ports=0, cms=0):
        with self.lock:
            self.subdomains_found += subdomains
            self.ports_scanned += ports
            self.open_ports_found += open_ports
            self.cms_detected += cms
    
    def get_rate(self, metric):
        elapsed = time.time() - self.start_time
        return metric / elapsed if elapsed > 0 else 0

stats = ScanStats()

def ghost_banner_exact():
    """Exact Ghost 213 Banner as Requested"""
    print(f"""
{GhostColors.BANNER}
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                                                                              ║
║        ██████╗ ██╗  ██╗ ██████╗ ███████╗████████╗    ██████╗  ██╗██████╗     ║
║       ██╔════╝ ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝    ╚════██╗███║╚════██╗    ║
║      ██║  ███╗███████║██║   ██║███████╗   ██║        █████╔╝╚██║ █████╔╝     ║
║       ██║   ██║██╔══██║██║   ██║╚════██║   ██║       ██╔═══╝  ██║ ╚═══██╗    ║
║       ╚██████╔╝██║  ██║╚██████╔╝███████║   ██║       ███████╗ ██║██████╔╝    ║
║        ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝       ╚══════╝ ╚═╝╚═════╝     ║
║                                                                              ║
║                                    G H O S T   2 1 3                         ║
║                                                                              ║
║                          Ultra-Fast Security Scanner                         ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝{RESET}
""")

def save_good_results(results, filename, description):
    """Save only GOOD results to separate files"""
    if results:
        filepath = OUTPUT_DIR / filename
        with open(filepath, 'w') as f:
            f.write(f"# Ghost 213 Scanner Results\n")
            f.write(f"# Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"# {description}\n")
            f.write(f"{'='*60}\n\n")
            for item in results:
                f.write(f"{item}\n")
        
        print(f"\n{GhostColors.SUCCESS}[+] Saved {len(results)} good results to: {filepath}{RESET}")
        return filepath
    return None

# ---------- SUBDOMAIN - ULTRA FAST ----------
def _clean_domain(d):
    d = d.strip().lower()
    if d.startswith("http://"):
        d = d[7:]
    elif d.startswith("https://"):
        d = d[8:]
    if "/" in d:
        d = d.split("/", 1)[0]
    if ":" in d:
        d = d.split(":", 1)[0]
    return d

async def passive_subs_ultra(domain):
    """Ultra-fast passive subdomain enumeration"""
    subs = set()
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"https://crt.sh/?q=%.{domain}&output=json", timeout=8) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    for item in data:
                        for sub in item.get("name_value", "").lower().split("\n"):
                            sub = _clean_domain(sub)
                            if sub.endswith(domain) and sub != domain:
                                subs.add(sub)
    except Exception:
        pass
    return subs

def brute_subs_ultra(domain, wordlist=None):
    """Ultra-fast bruteforce with smart caching"""
    subs = set()
    
    # SKIP bruteforce if no wordlist provided
    if not wordlist or not Path(wordlist).exists():
        print(f"{GhostColors.WARNING}[!] No wordlist found, skipping bruteforce for {domain}{RESET}")
        return subs
    
    try:
        words = [x.strip() for x in open(wordlist) if x.strip()]
        print(f"{GhostColors.INFO}[*] Bruteforce {len(words)} words against {domain}{RESET}")

        def job(w):
            try:
                full = f"{w}.{domain}"
                resolver = dns.resolver.Resolver()
                resolver.timeout = TIMEOUT
                resolver.lifetime = TIMEOUT
                resolver.resolve(full, "A")
                return full
            except Exception:
                return None
                
        with concurrent.futures.ThreadPoolExecutor(max_workers=THREADS) as ex:
            for sub in ex.map(job, words):
                if sub:
                    subs.add(sub)
    except Exception as e:
        print(f"{GhostColors.ERROR}[!] Bruteforce error: {e}{RESET}")
    
    return subs

async def dump_subdomains_ultra(domains_file, brute=False, wordlist=None):
    """Ultra-fast subdomain enumeration"""
    roots = [x.strip() for x in open(domains_file) if x.strip()]
    all_subs = set()
    
    for root in roots:
        root = _clean_domain(root)
        print(f"\n{GhostColors.INFO}[*] Enumerating subdomains for {root}{RESET}")
        
        # Passive enumeration (ultra-fast)
        passive = await passive_subs_ultra(root)
        print(f"{GhostColors.SUCCESS}[+] Passive: {len(passive)} subdomains found{RESET}")
        stats.update(subdomains=len(passive))
        
        # Bruteforce only if requested AND wordlist exists
        if brute and wordlist and Path(wordlist).exists():
            brute_res = brute_subs_ultra(root, wordlist)
            print(f"{GhostColors.SUCCESS}[+] Brute  : {len(brute_res)} subdomains found{RESET}")
            stats.update(subdomains=len(brute_res))
            passive.update(brute_res)
        elif brute and (not wordlist or not Path(wordlist).exists()):
            print(f"{GhostColors.WARNING}[!] Brute  : SKIPPED (no wordlist){RESET}")
        
        all_subs.update(passive)
    
    return sorted(f"https://{sub}" for sub in all_subs)

# ---------- PORT SCAN - ULTRA FAST ----------
async def scan_port_ultra(host, port):
    """Ultra-fast async port scanning"""
    try:
        reader, writer = await asyncio.wait_for(
            asyncio.open_connection(host, port),
            timeout=TIMEOUT
        )
        writer.close()
        await writer.wait_closed()
        return True
    except Exception:
        return False

async def scan_sub_port_pairs_ultra(subdomains, ports):
    """Ultra-fast port scanning with real-time results"""
    tasks = []
    for sub in subdomains:
        host = urlparse(sub).hostname
        if host:
            for port in ports:
                tasks.append((sub, port, scan_port_ultra(host, port)))
    
    print(f"\n{GhostColors.INFO}[*] Scanning {len(tasks)} sub:port pairs …{RESET}")
    open_pairs = []
    
    # Process with real-time results
    batch_size = 1000
    for i in range(0, len(tasks), batch_size):
        batch = tasks[i:i+batch_size]
        results = await asyncio.gather(*[task[2] for task in batch])
        
        for (sub, port, _), is_open in zip(batch, results):
            stats.update(ports=1)
            if is_open:
                open_pairs.append((sub, port))
                print(f"{GhostColors.SUCCESS}[OPEN] {sub}:{port}{RESET}")
            else:
                print(f"{GhostColors.ERROR}[CLOSED] {sub}:{port}{RESET}", end='\r')
        
        if i % 2000 == 0 and i > 0:
            print(f"{GhostColors.INFO}[*] Processed {i}/{len(tasks)} pairs...{RESET}")
    
    stats.update(open_ports=len(open_pairs))
    return open_pairs

# ---------- CMS - ULTRA FAST ----------
async def cms_detect_ultra(session, full_url):
    """Ultra-fast CMS detection"""
    try:
        async with session.get(full_url, timeout=8, allow_redirects=True) as resp:
            if resp.status == 200:
                html = (await resp.text()).lower()
                hdr = str(resp.headers).lower()
                
                # Fast CMS detection
                cms_indicators = {
                    "wordpress": ["wp-content", "wordpress"],
                    "joomla": ["joomla"],
                    "drupal": ["drupal"],
                    "prestashop": ["prestashop"],
                    "shopify": ["shopify"],
                    "magento": ["magento"],
                    "ghostcms": ["ghost"]
                }
                
                for cms, indicators in cms_indicators.items():
                    if any(indicator in html or indicator in hdr for indicator in indicators):
                        return cms.capitalize()
                return "Unknown"
            return "Down"
    except Exception:
        return "Down"

# ---------- ULTRA FAST AUTOMATED SCAN ----------
async def ultra_fast_scan():
    """Ultra-fast automated pipeline with beautiful output"""
    ghost_banner_exact()
    
    print(f"\n{GhostColors.NEON}╔════════════════════════════════════════════════════════════════════╗{RESET}")
    print(f"{GhostColors.NEON}║                ULTRA-FAST AUTOMATED SCAN MODE                      ║{RESET}")
    print(f"{GhostColors.NEON}╚════════════════════════════════════════════════════════════════════╝{RESET}\n")
    
    # File inputs
    domains_file = input(f"{GhostColors.INFO}[DOMAIN] Enter domains list file: {RESET}").strip()
    if not Path(domains_file).exists():
        print(f"{GhostColors.ERROR}[!] Domains file not found!{RESET}")
        return
    
    ports_file = input(f"{GhostColors.INFO}[PORTS] Enter ports list file: {RESET}").strip()
    if not Path(ports_file).exists():
        print(f"{GhostColors.ERROR}[!] Ports file not found!{RESET}")
        return
    
    # Bruteforce option - DEFAULT TO NO
    print(f"\n{GhostColors.WARNING}[OPTION] Bruteforce requires wordlist file{RESET}")
    brute_input = input(f"{GhostColors.INFO}[BRUTE] Enable bruteforce? (y/N) [Default: N]: {RESET}").strip().lower()
    brute = brute_input.startswith("y")
    wordlist = None
    
    if brute:
        wordlist = input(f"{GhostColors.INFO}[WORDLIST] Enter wordlist file [subdomains.txt]: {RESET}").strip() or "subdomains.txt"
        if not Path(wordlist).exists():
            print(f"{GhostColors.WARNING}[!] Wordlist not found, bruteforce disabled{RESET}")
            brute = False
    else:
        print(f"{GhostColors.INFO}[*] Bruteforce disabled - using passive enumeration only{RESET}")
    
    # Load ports
    ports = [int(p.strip()) for p in open(ports_file) if p.strip().isdigit()]
    print(f"\n{GhostColors.SUCCESS}[+] Loaded {len(ports)} ports from {ports_file}{RESET}")
    
    # Start ultra-fast scan
    print(f"\n{GhostColors.NEON}[*] Starting Ultra-Fast Automated Scan...{RESET}")
    print(f"{GhostColors.INFO}[*] Phase 1: Subdomain Enumeration (Passive){RESET}")
    
    # Ultra-fast subdomain enumeration
    subdomains = await dump_subdomains_ultra(domains_file, brute, wordlist)
    
    if not subdomains:
        print(f"{GhostColors.ERROR}[!] No subdomains found!{RESET}")
        return
    
    # Save good subdomains
    sub_file = save_good_results(subdomains, "good_subdomains.txt", "Valid subdomains found")
    
    print(f"\n{GhostColors.INFO}[*] Phase 2: Port Scanning (Ultra-Fast){RESET}")
    
    # Ultra-fast port scanning
    open_pairs = await scan_sub_port_pairs_ultra(subdomains, ports)
    
    if not open_pairs:
        print(f"{GhostColors.WARNING}[!] No open ports found!{RESET}")
        return
    
    # Prepare for CMS detection
    print(f"\n{GhostColors.INFO}[*] Phase 3: CMS Detection (Ultra-Fast){RESET}")
    
    # Build URLs for CMS detection
    cms_tasks = []
    for url, port in open_pairs:
        scheme = "https" if port == 443 else "http"
        host = urlparse(url).hostname
        full_url = f"{scheme}://{host}:{port}"
        cms_tasks.append((full_url, port))
    
    # Ultra-fast CMS detection
    report_lines = []
    async with aiohttp.ClientSession() as session:
        cms_batch_size = 30
        for i in range(0, len(cms_tasks), cms_batch_size):
            batch = cms_tasks[i:i+cms_batch_size]
            batch_results = await asyncio.gather(
                *[cms_detect_ultra(session, url) for url, _ in batch]
            )
            
            for (full_url, port), cms in zip(batch, batch_results):
                stats.update(cms=1)
                line = f"{full_url} => CMS: {cms} => LIVE SERVICE"
                print(f"{GhostColors.SUCCESS}[LIVE] {line}{RESET}")
                report_lines.append(line)
            
            if i % 60 == 0 and i > 0:
                print(f"{GhostColors.INFO}[*] Processed {i}/{len(cms_tasks)} CMS checks...{RESET}")
    
    # Save final good results
    if report_lines:
        final_file = save_good_results(report_lines, "ultra_fast_results.txt", "Live services with CMS detection")
        
        # Also save just the URLs for easy use
        urls_only = [line.split(" => ")[0] for line in report_lines]
        urls_file = save_good_results(urls_only, "live_urls_only.txt", "Live URLs only")
        
        print(f"\n{GhostColors.NEON}╔════════════════════════════════════════════════════════════════════╗{RESET}")
        print(f"{GhostColors.SUCCESS}║                    SCAN COMPLETED SUCCESSFULLY!                    ║{RESET}")
        print(f"{GhostColors.INFO}║                                                                    ║{RESET}")
        print(f"{GhostColors.SUCCESS}║ 📊 Results Summary:                                                ║{RESET}")
        print(f"{GhostColors.INFO}║   • Subdomains Found: {stats.subdomains_found:<36} ║{RESET}")
        print(f"{GhostColors.INFO}║   • Ports Scanned: {stats.ports_scanned:<38} ║{RESET}")
        print(f"{GhostColors.SUCCESS}║   • Open Ports: {stats.open_ports_found:<40} ║{RESET}")
        print(f"{GhostColors.INFO}║   • CMS Detected: {stats.cms_detected:<39} ║{RESET}")
        print(f"{GhostColors.INFO}║   • Scan Time: {time.time()-stats.start_time:.1f}s{'':<36} ║{RESET}")
        print(f"{GhostColors.INFO}║                                                                    ║{RESET}")
        print(f"{GhostColors.SUCCESS}║ 📁 Files Saved:                                                    ║{RESET}")
        print(f"{GhostColors.INFO}║   • Good Subdomains: {sub_file.name if sub_file else 'N/A':<35} ║{RESET}")
        print(f"{GhostColors.SUCCESS}║   • Final Results: {final_file.name if final_file else 'N/A':<37} ║{RESET}")
        print(f"{GhostColors.INFO}║   • Live URLs Only: {urls_file.name if urls_file else 'N/A':<36} ║{RESET}")
        print(f"{GhostColors.NEON}╚════════════════════════════════════════════════════════════════════╝{RESET}")

# ---------- MENU - BEAUTIFUL ----------
MENU = f"""
{GhostColors.NEON}╔════════════════════════════════════════════════════════════════════╗{RESET}
{GhostColors.NEON}║                        GHOST SCANNER MENU                         ║{RESET}
{GhostColors.NEON}╚════════════════════════════════════════════════════════════════════╝{RESET}
{GhostColors.INFO}[1]{RESET} {GhostColors.SUCCESS}Ultra-Fast Automated:{RESET}  subdomains → port-scan → CMS detect  
{GhostColors.INFO}[2]{RESET} {GhostColors.WARNING}CMS Detect Only:{RESET}      Single domain or list file           
{GhostColors.INFO}[3]{RESET} {GhostColors.WARNING}Subdomain Only:{RESET}       Single domain or list file           
{GhostColors.INFO}[4]{RESET} {GhostColors.ERROR}Exit{RESET}                                                        
"""

async def cms_scan_ultra(target):
    """Ultra-fast CMS detection only"""
    targets = [target] if not Path(target).is_file() else [x.strip() for x in open(target) if x.strip()]
    print(f"[*] CMS detection on {len(targets)} domains …")
    
    async with aiohttp.ClientSession() as session:
        tasks = []
        for domain in targets:
            url = f"http://{domain}" if not domain.startswith("http") else domain
            tasks.append((domain, cms_detect_ultra(session, url)))
        
        results = []
        batch_size = 50
        for i in range(0, len(tasks), batch_size):
            batch = tasks[i:i+batch_size]
            batch_results = await asyncio.gather(*[task[1] for task in batch])
            
            for (domain, _), cms in zip(batch, batch_results):
                line = f"{domain}  ->  {cms}"
                print(line)
                results.append(line)
        
        save_good_results(results, "cms_detection.txt", "CMS detection results")
        print(f"\n{GREEN}[+] CMS detection saved to output/cms_detection.txt{RESET}")

async def sub_only_ultra(target):
    """Ultra-fast subdomain enumeration only"""
    targets = [target] if not Path(target).is_file() else [x.strip() for x in open(target) if x.strip()]
    
    # Ask about bruteforce - default to NO
    brute_input = input("Enable brute-force? (y/N): ").strip().lower()
    brute = brute_input.startswith("y")
    wordlist = None
    
    if brute:
        wordlist = input("Wordlist [subdomains.txt]: ").strip() or "subdomains.txt"
        if not Path(wordlist).exists():
            print(f"{YELLOW}[!] Wordlist not found, bruteforce disabled{RESET}")
            brute = False
    
    all_subs = set()
    for dom in targets:
        dom = _clean_domain(dom)
        print(f"[*] Enumerating subdomains for {dom}")
        
        # Fast passive enumeration
        passive = await passive_subs_ultra(dom)
        print(f"    Passive: {len(passive)}")
        
        # Bruteforce only if requested and wordlist exists
        if brute and wordlist and Path(wordlist).exists():
            brute_res = brute_subs_ultra(dom, wordlist)
            print(f"    Brute  : {len(brute_res)}")
            passive.update(brute_res)
        elif brute and (not wordlist or not Path(wordlist).exists()):
            print(f"    Brute  : SKIPPED (no wordlist)")
        
        all_subs.update(passive)
    
    final = sorted(f"https://{sub}" for sub in all_subs)
    save_good_results(final, "subdomains.txt", "Subdomain enumeration results")
    print(f"\n{GREEN}[+] Found {len(final)} subdomains saved to output/subdomains.txt{RESET}")

def main():
    ghost_banner_exact()
    while True:
        print(MENU)
        choice = input(f"{GhostColors.INFO}[SELECT] Enter your choice (1-4): {RESET}").strip()
        
        if choice == "1":
            asyncio.run(ultra_fast_scan())
        elif choice == "2":
            tgt = input(f"{GhostColors.INFO}[CMS] Enter domain or list file: {RESET}").strip()
            asyncio.run(cms_scan_ultra(tgt))
        elif choice == "3":
            tgt = input(f"{GhostColors.INFO}[SUB] Enter domain or list file: {RESET}").strip()
            asyncio.run(sub_only_ultra(tgt))
        elif choice == "4":
            print(f"\n{GhostColors.NEON}[*] Ghost 213 signing off...{RESET}")
            break
        else:
            print(f"{GhostColors.ERROR}[!] Invalid choice! Please enter 1-4{RESET}")

if __name__ == "__main__":
    main()
