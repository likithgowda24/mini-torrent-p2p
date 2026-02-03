import hashlib

CHUNK_SIZE = 1024  # 1KB

def split_file(filename):
    chunks = []
    with open(filename, "rb") as f:
        while True:
            data = f.read(CHUNK_SIZE)
            if not data:
                break
            chunks.append(data)
    return chunks

def hash_chunk(chunk):
    return hashlib.sha256(chunk).hexdigest()
