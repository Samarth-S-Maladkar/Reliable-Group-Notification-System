from security.encryption import decrypt_message, encrypt_message

SERVER_IP = "127.0.0.1"
SERVER_PORT = 5000

def receive_messages(sock, client_id):

    while True:

        data, addr = sock.recvfrom(2048)

        message = decrypt_message(data)

        parts = message.split("|")

        if parts[0] == "NOTIFY":

            seq = parts[1]
            msg = parts[2]

            print(f"\nNotification: {msg}")

            ack = f"ACK|{seq}|{client_id}"

            sock.sendto(
                encrypt_message(ack),
                (SERVER_IP, SERVER_PORT)
            )