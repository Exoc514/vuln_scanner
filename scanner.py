import socket
import threading

# Color for terminal (optional, looks nice in demo)
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    END = '\033[0m'

# Known vulnerabilities (expanded)
KNOWN_VULNS = {
    21: "FTP - Anonymous Login Vulnerability",
    22: "SSH - Weak configurations or brute force risk",
    23: "Telnet - Insecure, avoid using (use SSH instead)",
    25: "SMTP - Open relay or email spoofing risk",
    53: "DNS - Cache poisoning risk",
    80: "HTTP - Outdated web server or injection risk",
    110: "POP3 - Cleartext passwords vulnerability",
    135: "RPC - Exposed Windows RPC service",
    139: "NetBIOS - File/Printer sharing, can be exploited",
    143: "IMAP - Weak authentication risk",
    443: "HTTPS - Possible SSL/TLS misconfigurations",
    445: "SMB - Exposed file sharing, risk of malware/ransomware",
    3306: "MySQL - Default credentials risk",
    3389: "RDP - Brute force vulnerability"
}

# Thread worker
def scan_port(target, port, open_ports):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.2)
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"{Colors.GREEN}Port {port} is OPEN{Colors.END}")
            open_ports.append(port)
        s.close()
    except:
        pass

# Multi-threaded scan
def threaded_scan(target, ports):
    print(f"\n[+] Scanning {target} on selected ports...")
    open_ports = []
    threads = []

    for port in ports:
        t = threading.Thread(target=scan_port, args=(target, port, open_ports))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return sorted(open_ports)

# Vulnerability check
def check_vulnerabilities(open_ports):
    print("\n[+] Checking for known vulnerabilities...")
    findings = {}
    for port in open_ports:
        if port in KNOWN_VULNS:
            findings[port] = KNOWN_VULNS[port]
            print(f"{Colors.RED} [!] Port {port}: {KNOWN_VULNS[port]}{Colors.END}")
    return findings

# Report generator
def generate_report(target, open_ports, findings):
    with open("scan_report.txt", "w") as f:
        f.write(f"Scan Report for {target}\n")
        f.write("="*60 + "\n")
        f.write("Open Ports:\n")
        if open_ports:
            for port in open_ports:
                f.write(f" - {port}\n")
        else:
            f.write(" - No open ports found.\n")
        f.write("\nVulnerability Findings:\n")
        if findings:
            for port, vuln in findings.items():
                f.write(f" - Port {port}: {vuln}\n")
        else:
            f.write(" - No known vulnerabilities found.\n")
    print("\n[+] Report saved to scan_report.txt")

# Main function
if __name__ == "__main__":
    target = input("Enter target IP or domain: ")

    # Common demo ports (expandable)
    common_ports = [21,22,23,25,53,80,110,135,139,143,443,445,3306,3389]

    open_ports = threaded_scan(target, common_ports)
    findings = check_vulnerabilities(open_ports)
    generate_report(target, open_ports, findings)
