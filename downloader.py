import socket
from utils import CHUNK_SIZE

OUTPUT_FILE = "downloaded.txt"

def download():
    s = socket.socket()
    s.connect(("localhost", 6000))

    # Request first chunk
    s.send(b"0")

    data = s.recv(CHUNK_SIZE)
    s.close()

    if not data:
        print("❌ No data received from seeder")
        return

    with open(OUTPUT_FILE, "wb") as f:
        f.write(data)

    print("✅ Download complete. File saved as downloaded.txt")

download()
