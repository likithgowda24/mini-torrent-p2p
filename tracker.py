import socket
import threading

peers = []

def handle_client(conn):
    data = conn.recv(1024).decode()
    if data.startswith("REGISTER"):
        addr = data.split()[1]
        peers.append(addr)
        conn.send("REGISTERED".encode())
    elif data == "GET_PEERS":
        conn.send(",".join(peers).encode())
    conn.close()

server = socket.socket()
server.bind(("localhost", 5000))
server.listen(5)

print("Tracker running on port 5000")

while True:
    conn, _ = server.accept()
    threading.Thread(target=handle_client, args=(conn,)).start()
