import socket
from utils import split_file

FILENAME = "shared_file.txt"
PORT = 6000

chunks = split_file(FILENAME)
print("Chunks available:", len(chunks))

def start_seeder():
    s = socket.socket()
    s.bind(("localhost", PORT))
    s.listen(5)
    print("Seeder running on port", PORT)

    while True:
        conn, _ = s.accept()
        index = int(conn.recv(1024).decode())
        print("Sending chunk:", index)
        conn.send(chunks[index])
        conn.close()

start_seeder()
