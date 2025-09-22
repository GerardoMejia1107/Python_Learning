import socket

# Creation of a TCP socket



def scan_port(host: str, start: int, end: int):
  history = {}
  outcome = None
  
  for port in range(start, end+1):
    try:
      s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
      s.settimeout(0.5)
      outcome = s.connect_ex((host, port))

      if outcome != 0:
        history[port] = "closed"
      else:
        history[port] = "open"
      s.close()

    except socket.error as e:
      print(f"Error: {e}")
  for port, status in history.items():
    if(status == "open"):
      print(f"Port: {port} - Status: {status}")

scan_port("127.0.0.1", 1, 5000)

