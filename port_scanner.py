"""Beginner port scanner - scan only your own computer / devices you own."""
import socket, sys

COMMON = {21:"FTP",22:"SSH",23:"Telnet",25:"SMTP",53:"DNS",80:"HTTP",443:"HTTPS",3306:"MySQL",3389:"RDP",8080:"HTTP-alt"}

def scan(host, ports):
    print(f"Scanning {host} ...")
    open_ports = []
    for p in ports:
        s = socket.socket()
        s.settimeout(0.4)
        if s.connect_ex((host, p)) == 0:
            banner = ""
            try:
                banner = s.recv(1024).decode(errors="ignore").strip()
            except:
                pass
            result = f"OPEN  {p:<6} {COMMON.get(p,'unknown')}  {banner}"
            print(" ", result)
            open_ports.append(result)
        s.close()
    with open("scan_results.txt", "w") as f:
        f.write(f"Scan results for {host}\n")
        for line in open_ports:
            f.write(line + "\n")
    print("Done. Results saved to scan_results.txt")

if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    start = int(input("Start port: "))
    end = int(input("End port: "))
    scan(host, range(start, end + 1))
