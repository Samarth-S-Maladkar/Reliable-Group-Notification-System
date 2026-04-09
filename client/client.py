import socket
import threading
from .receiver import receive_messages
from security.encryption import encrypt_message

SERVER_IP = "127.0.0.1"
SERVER_PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

client_id = input("Enter client id: ")

sub_packet = f"SUB|{client_id}"

sock.sendto(encrypt_message(sub_packet), (SERVER_IP, SERVER_PORT))

threading.Thread(
    target=receive_messages,
    args=(sock, client_id),
    daemon=True
).start()

while True:
    pass