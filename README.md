# Python Port Scanner

A beginner-friendly port scanner with banner grabbing, built while learning cybersecurity.

## Features
- Scans a user-entered port range
- Identifies common services (FTP, SSH, HTTP, etc.)
- Grabs service banners from open ports
- Saves results to scan_results.txt

## Usage
python port_scanner.py 127.0.0.1

Then enter the start and end ports when asked.

## Note
Only scan your own computer or devices you own / have permission to test.

## Test result
Tested on 19 Dec 2026 against a Kali Linux VM (SSH forwarded to host port 2222):
the scanner detected the open port and grabbed the banner
`SSH-2.0-OpenSSH_10.6p2 Debian-1`.
