import socket
import threading
import time
import random

from tests.packet_loss_simulator import PacketLossSimulator
from security.encryption import encrypt_message, decrypt_message

SERVER_IP = "127.0.0.1"
SERVER_PORT = 5000

loss_simulator = PacketLossSimulator(loss_rate=0.2)

def client_worker(client_id):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Subscribe
    sub_msg = f"SUB|{client_id}"
    sock.sendto(encrypt_message(sub_msg), (SERVER_IP, SERVER_PORT))

    while True:
        try:
            data, _ = sock.recvfrom(4096)

            message = decrypt_message(data)
            parts = message.split("|")

            if parts[0] == "NOTIFY":
                seq = parts[1]
                msg = parts[2]

                print(f"[CLIENT {client_id}] Received: {msg} (seq {seq})")


                # Simulate packet loss
                if loss_simulator.should_drop():
                    print(f"[CLIENT {client_id}] ❌ Dropped ACK for seq {seq}")
                    continue

                # Simulate processing delay (for realism)
                time.sleep(random.uniform(0.01, 0.1))

                ack = f"ACK|{seq}|{client_id}"
                sock.sendto(encrypt_message(ack), (SERVER_IP, SERVER_PORT))

        except Exception:
            continue


def start_clients(num_clients):
    threads = []

    for i in range(num_clients):
        client_id = f"C{i+1}"
        t = threading.Thread(target=client_worker, args=(client_id,))
        t.daemon = True
        t.start()
        threads.append(t)

    print(f"{num_clients} clients started.")

    # Keep main thread alive
    while True:
        time.sleep(1)


if __name__ == "__main__":
    n = int(input("Enter number of clients: "))
    start_clients(n)