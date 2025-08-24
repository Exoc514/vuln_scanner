# Simple Vulnerability Scanner

## Objective
Create a basic scanner to identify open ports and known vulnerabilities on a target machine. This project demonstrates basic vulnerability scanning techniques and network analysis using Python.

---

## Key Features
- Python script using `socket` and `threading` for fast port scanning.
- Scans common ports and known services for potential vulnerabilities.
- Generates a professional vulnerability report (`scan_report.txt`).
- Multi-threaded scanning ensures fast results even for many ports.
- Expanded vulnerability dictionary, including Windows-specific services (e.g., RPC, SMB, NetBIOS).

---

## Skills Involved
- Python scripting
- Network scanning techniques
- Basic vulnerability assessment
- Multi-threaded programming
- File handling and report generation

---

## Learning Outcomes
- Understand how basic vulnerability scanning works.
- Learn to use Python for network analysis.
- Interpret scan results for security assessment.
- Gain hands-on experience with open ports and common network services.

---

## Safe IPs to Scan (Demo Purposes)
To avoid legal issues, scan only devices you own or are allowed to test:

| IP Address       | Description |
|-----------------|-------------|
| `127.0.0.1`      | Localhost — your own computer. Safe for testing services like HTTP, SSH, or Python server. |
| `0.0.0.0`        | Refers to all local IPs on your machine. |
| `192.168.1.x`    | Devices in your home Wi-Fi network (e.g., router, phone, laptop). |
| `10.0.0.x`       | Private home/office network range. |
| `172.16.x.x`     | Private network range, used in labs or offices. |
| `localhost`      | Same as 127.0.0.1. |

**Optional Demo Servers:**
- Python HTTP server on localhost:  
  ```bash
  python -m http.server 8080

###Run the scanner:

python scanner.py

Enter the target IP (e.g., 127.0.0.1 or your home network device).

Wait for scanning to complete — open ports and vulnerabilities will be displayed.

Check the generated report:scan_report.txt
