import requests
import argparse
import sys
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from concurrent.futures import ThreadPoolExecutor

# Author: Donepudi Dheeraj Sai
# Version: 4.0 - Recursive + Web Scraping + Vulnerability Detection

def show_banner():
    RED = '\033[31m'
    GOLD = '\033[33m'
    CYAN = '\033[36m'
    RESET = '\033[0m'
    
    arrow = f"""
    {RED}               *
    {RED}              ***
    {GOLD}      ----------{RED}>>{GOLD}---------------------->
    {RED}              ***
    {RED}               *
    {GOLD}             (
    {GOLD}              \\
    {GOLD}               )
    {GOLD}              /
    {GOLD}             ({RESET}
    """
    print(arrow)
    print(f"{CYAN}" + "="*60)
    print(f"{CYAN}   DirBow V4.0 - THE ULTIMATE WEBSPACE HUNTER")
    print(f"{CYAN}   Recursive Scanning | Web Scraper | Vulnerability Alerts")
    print(f"{CYAN}   Author: Donepudi Dheeraj Sai")
    print(f"{CYAN}" + "="*60 + f"{RESET}")

VULN_FILES = [".env", ".git/config", "wp-config.php", "config.php.bak", ".sql", "backup.zip", "phpinfo.php"]

def scrape_links(url, user_agent):
    """Extracts unique links from a page to build a dynamic wordlist."""
    found_paths = set()
    try:
        headers = {'User-Agent': user_agent}
        response = requests.get(url, headers=headers, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')
        for link in soup.find_all('a', href=True):
            path = urlparse(link['href']).path
            if path and path != "/":
                found_paths.add(path.strip("/"))
    except:
        pass
    return found_paths

def scan(url, path, extensions, status_codes, user_agent):
    full_url = f"{url.rstrip('/')}/{path.lstrip('/')}"
    headers = {'User-Agent': user_agent}
    
    try:
        response = requests.get(full_url, headers=headers, timeout=5, allow_redirects=False)
        if response.status_code in status_codes:
            is_vuln = any(v in path for v in VULN_FILES)
            alert = " [!] VULNERABLE FILE DETECTED !!!" if is_vuln else ""
            color = '\033[31m' if is_vuln else '\033[32m'
            
            print(f"{color}[{response.status_code}] {full_url}{alert}\033[0m")
            
            # If it looks like a directory, return it for recursion
            if response.status_code in [200, 301] and "." not in path:
                return full_url
    except:
        pass
    return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-u", "--url", required=True, help="Target URL")
    parser.add_argument("-w", "--wordlist", required=True, help="Base Wordlist")
    parser.add_argument("-e", "--extensions", help="Extensions (e.g. php,txt)")
    parser.add_argument("-t", "--threads", type=int, default=40)
    parser.add_argument("-d", "--depth", type=int, default=2)
    
    args = parser.parse_args()
    show_banner()

    status_codes = [200, 204, 301, 302, 403]
    ext_list = args.extensions.split(",") if args.extensions else []
    
    # Load Initial Wordlist
    with open(args.wordlist, 'r') as f:
        base_words = [line.strip() for line in f if line.strip()]

    queue = [(args.url, 0)]
    scanned = set()

    while queue:
        current_target, current_depth = queue.pop(0)
        if current_depth > args.depth or current_target in scanned:
            continue
        
        scanned.add(current_target)
        print(f"\n\033[33m[*] Crawling & Scanning: {current_target} (Depth {current_depth})\033[0m")

        # Step 1: Dynamic Scraping (New Feature)
        discovered_words = scrape_links(current_target, "DirDheeraj/4.0")
        combined_words = list(set(base_words) | discovered_words)

        # Step 2: Multi-threaded Fuzzing
        with ThreadPoolExecutor(max_workers=args.threads) as executor:
            futures = []
            for word in combined_words:
                futures.append(executor.submit(scan, current_target, word, ext_list, status_codes, "DirDheeraj/4.0"))
            
            for f in futures:
                new_dir = f.result()
                if new_dir:
                    queue.append((new_dir, current_depth + 1))

if __name__ == "__main__":
    main()
