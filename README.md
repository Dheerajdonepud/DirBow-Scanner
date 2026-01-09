# DirBow-Scanner
A multi-threaded, recursive web directory fuzzer and vulnerability scanner built in Python.

# 🏹 DirBow V4.0 - Ultimate Web Fuzzer
Author: Donepudi Dheeraj Sai  
Version: 4.0 (Recursive + OSINT Scraper)

## 🚀 Features
- **Recursive Scanning:** Automatically crawls discovered subdirectories.
- **Vulnerability Detection:** Flags sensitive files like `.env`, `.git`, and backups in RED.
- **Dynamic Wordlist:** Scrapes links from the target website to build a custom dictionary on-the-fly.
- **Performance:** Multi-threaded using `ThreadPoolExecutor` for high-speed reconnaissance.

## 🛠️ Installation
```bash
git clone [https://github.com/YOUR_USERNAME/DirBow-Scanner.git](https://github.com/YOUR_USERNAME/DirBow-Scanner.git)
cd DirBow-Scanner
pip install -r requirements.txt

## Usage
python3 dirbow.py -u [https://example.com](https://example.com) -w /path/to/wordlist.txt -e php,txt -t 50

## Disclaimer
This tool is for educational and ethical hacking purposes only. Do not use without permission.


