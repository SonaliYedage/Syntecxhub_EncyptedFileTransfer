import socket
import ssl
import hashlib
import hmac
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 5000

AES_KEY = b'0123456789abcdef0123456789abcdef'
HMAC_KEY = b'supersecretkey123'

def encrypt_file(data):
    iv = secrets.token_bytes(16)

    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(data) + padder.finalize()

    cipher = Cipher(algorithms.AES(AES_KEY), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()

    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    return iv + ciphertext

def generate_hmac(data):
    return hmac.new(HMAC_KEY, data, hashlib.sha256).digest()

def send_file(filename):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    secure_sock = context.wrap_socket(sock, server_hostname=SERVER_HOST)
    secure_sock.connect((SERVER_HOST, SERVER_PORT))

    with open(filename, 'rb') as f:
        file_data = f.read()

    encrypted_data = encrypt_file(file_data)
    file_hmac = generate_hmac(encrypted_data)

    secure_sock.sendall(len(filename).to_bytes(4, 'big'))
    secure_sock.sendall(filename.encode())

    secure_sock.sendall(len(encrypted_data).to_bytes(8, 'big'))
    secure_sock.sendall(encrypted_data)

    secure_sock.sendall(file_hmac)

    print("File sent securely.")
    secure_sock.close()

if __name__ == "__main__":
    send_file("test.txt")
