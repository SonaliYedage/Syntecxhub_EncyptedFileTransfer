import socket
import ssl
import os
import hashlib
import hmac

HOST = '0.0.0.0'
PORT = 5000
HMAC_KEY = b'supersecretkey123'

def verify_hmac(data, received_hmac):
    calculated = hmac.new(HMAC_KEY, data, hashlib.sha256).digest()
    return hmac.compare_digest(calculated, received_hmac)

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="server.crt", keyfile="server.key")

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind((HOST, PORT))
sock.listen(5)

print("Server started... Waiting for connection.")

while True:
    client_socket, addr = sock.accept()
    secure_socket = context.wrap_socket(client_socket, server_side=True)

    print("Connected from:", addr)

    filename_size = int.from_bytes(secure_socket.recv(4), 'big')
    filename = secure_socket.recv(filename_size).decode()

    file_size = int.from_bytes(secure_socket.recv(8), 'big')

    received_data = b''
    while len(received_data) < file_size:
        chunk = secure_socket.recv(4096)
        if not chunk:
            break
        received_data += chunk

    received_hmac = secure_socket.recv(32)

    if verify_hmac(received_data, received_hmac):
        with open(f"stored_files/{filename}.enc", "wb") as f:
            f.write(received_data)
        print("File stored securely.")
    else:
        print("Integrity check failed!")

    secure_socket.close()
