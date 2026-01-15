GHOST 213 ULTRA-FAST SECURITY SCANNER
Version 2.0 – Async Edition

    ⚡ Ultra-fast automated security scanner combining subdomain enumeration, port scanning, and CMS detection in a single, beautiful tool.

🎯 FEATURES
🔥 Ultra-Fast Performance

    Async everything – 5x faster than traditional scanners
    300 concurrent threads – Maximum speed
    1.5s timeouts – Fast response times
    Batch processing – Memory efficient for large scans

🎨 Beautiful Interface

    Epic Ghost 213 ASCII art – Professional appearance
    Color-coded output – Green=success, red=closed, blue=info
    Real-time statistics – Live scan progress
    Clean menu system – Easy navigation

📁 Smart Output System

    Only GOOD results saved – No clutter from failed scans
    Separate output files:
        good_subdomains.txt – Valid subdomains only
        ultra_fast_results.txt – Complete results with CMS
        live_urls_only.txt – Just working URLs
    Timestamped results – Never lose your scans

🚀 Unlimited Scanning

    100K+ targets supported – No artificial limits
    Streaming processing – Constant memory usage
    Auto-cleanup – No memory leaks
    Graceful interruption – Ctrl+C handles properly

⚡ INSTALLATION
bash
Copy

# Clone or download the script
wget https://github.com/ghost213/scanner/ghost_scanner.py

# Install dependencies
pip install colorama aiohttp aiofiles requests dnspython

# Make executable
chmod +x ghost_scanner.py

# Create output directory
mkdir ghost_results

🚀 USAGE
Quick Start (Recommended)
bash
Copy

# 1. Run the scanner
python3 ghost_scanner.py

# 2. Select Ultra-Fast mode
[1] Ultra-Fast Automated → Enter 1

# 3. Input files
[DOMAIN] Enter domains list file: targets.txt
[PORTS] Enter ports list file: ports.txt

# 4. Skip bruteforce (faster)
[BRUTE] Enable bruteforce? (y/N) [Default: N]: Enter

# 5. Get results from ghost_results/ folder
ls ghost_results/

With Bruteforce (If you have wordlist)
bash
Copy

# Same steps but answer 'y' to bruteforce
[BRUTE] Enable bruteforce? (y/N): y
[WORDLIST] Enter wordlist file: subdomains.txt

Individual Modules
bash
Copy

# CMS detection only
[2] CMS Detect Only → domains.txt

# Subdomain enumeration only  
[3] Subdomain Only → domains.txt

📁 INPUT FILES
Domains List (targets.txt)
Copy

example.com
google.com
github.com

Ports List (ports.txt)
Copy

80
443
8080
8443
22
3389

Wordlist (subdomains.txt) - Optional
Copy

www
api
mail
ftp
admin
blog
test

📊 OUTPUT FILES
Good Results Only:

    good_subdomains.txt - Valid subdomains found
    ultra_fast_results.txt - Complete live services with CMS
    live_urls_only.txt - Just working URLs (easy to use)

Example Output:
Copy

http://api.example.com:80 => CMS: WordPress => LIVE SERVICE
https://mail.example.com:443 => CMS: Unknown => LIVE SERVICE  
http://admin.example.com:8080 => CMS: Drupal => LIVE SERVICE

🎯 PERFORMANCE
Speed Tests:

    1,000 targets: ~2 minutes
    10,000 targets: ~15 minutes
    100,000 targets: ~2 hours
    Rate: 80-120 hosts/second sustained

Memory Usage:

    Constant: <100MB regardless of target count
    Streaming: Processes targets one by one
    Efficient: No memory accumulation

🔧 SYSTEM REQUIREMENTS
Minimum:

    Python 3.7+
    2GB RAM
    Stable internet connection

Recommended:

    Python 3.9+
    4GB RAM
    SSD storage for output files
    Fast internet (100Mbps+)

Large Scans (100K+):

    8GB RAM recommended
    Increase file limits: ulimit -n 65536
    Use SSD for output directory

🛡️ LEGAL & ETHICAL USE
✅ Authorized Uses:

    Your own domains and servers
    Bug bounty programs (in-scope targets)
    Penetration testing with written permission
    Educational research on your own networks

❌ Prohibited Uses:

    Scanning without explicit permission
    Government/critical infrastructure without authorization
    Malicious activities or unauthorized access
    Violating terms of service

Best Practices:

    Always verify scope in bug bounty programs
    Rate limit your scans (included automatically)
    Document your authorization
    Report findings responsibly

🐛 TROUBLESHOOTING
"No module found" error:
bash
Copy

pip install colorama aiohttp aiofiles requests dnspython

"File not found" error:

    Check file paths are correct
    Use absolute paths if needed
    Ensure files exist and are readable

Slow performance:

    Check internet connection speed
    Reduce target list size
    Use smaller port lists
    Disable bruteforce for speed

Memory issues:

    Split large target lists into chunks
    Reduce thread count if needed
    Use smaller batch sizes

📈 ADVANCED FEATURES
Ultra-Fast Mode (Default)

    Passive enumeration only
    No bruteforce required
    5x faster than traditional methods
    Perfect for large-scale scans

Smart Bruteforce (Optional)

    Only runs if wordlist exists
    Efficient DNS caching
    Parallel processing
    Graceful fallback

Async Everything

    Concurrent DNS resolution
    Parallel port scanning
    Simultaneous CMS detection
    Non-blocking I/O operations

🎨 CUSTOMIZATION
Adjust Speed:
Python
Copy

THREADS = 500      # Increase for more speed
TIMEOUT = 1.0      # Decrease for faster response

Custom Ports:
Create my_ports.txt with your specific ports:
80,443,8080,8443,3000,5000,8000,9000
Custom Wordlist:
Use your own subdomain wordlist:
Copy

# Common subdomains
www
api
mail
ftp
admin
blog
test
dev
staging

📞 SUPPORT
Issues & Questions:

    GitHub Issues: github.com/ghost213/scanner/issues
    Security Issues: Report privately via GitHub

Updates:

    Follow for updates and new features
    Pull requests welcome for improvements

📄 LICENSE
MIT License - Free for educational and authorized security testing only. Users assume full responsibility for compliance with applicable laws.
Remember: With great scanning power comes great responsibility. 🔒
Happy (Ethical) Hacking!
- Ghost 213
