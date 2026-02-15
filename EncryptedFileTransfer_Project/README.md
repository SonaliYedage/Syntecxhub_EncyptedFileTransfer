# Encrypted File Transfer & Secure Storage

## Features
- AES-256 Encryption
- HMAC-SHA256 Integrity Check
- TLS Secure Channel
- Encrypted File Storage on Server

## Setup Instructions

1. Install dependencies:
   pip install -r requirements.txt

2. Generate SSL certificate:
   openssl req -new -x509 -days 365 -nodes -out server.crt -keyout server.key

3. Run server:
   python server.py

4. Run client:
   python client.py

Encrypted files will be stored inside the 'stored_files' folder.
