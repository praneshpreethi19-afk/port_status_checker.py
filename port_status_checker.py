import socket

host = input("Enter host (default 127.0.0.1): ") or "127.0.0.1"
port = int(input("Enter port number: "))

with socket.socket() as s:
    s.settimeout(1.5)
    status = "OPEN" if s.connect_ex((host, port)) == 0 else "CLOSED"
    print(f"Port {port} on {host} is {status}")
