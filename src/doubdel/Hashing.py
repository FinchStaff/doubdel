import hashlib

## FILE CHUNK CONSTANTS ##
KILOBYTE=1024
FILE_CHUNK_SIZE= KILOBYTE * 8


def GetFileHash(filePath):
    hashAlg = hashlib.sha256()
    file = open(filePath, "rb")
    HashFile(hashAlg, file)
    file.close()
    return hashAlg.hexdigest()

def HashFile(hashAlg, file):
    while chunk := file.read(FILE_CHUNK_SIZE):
        hashAlg.update(chunk)