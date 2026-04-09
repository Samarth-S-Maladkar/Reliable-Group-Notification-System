import socket
import threading
import time

send_times = {}   # seq -> send time
total_acks = 0
start_time = time.time()

from .client_manager import ClientManager
from .retransmission import RetransmissionManager
from security.encryption import encrypt_message, decrypt_message

SERVER_IP = "127.0.0.1"
SERVER_PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

sock.bind((SERVER_IP, SERVER_PORT))

print("Server running on port 5000")

client_manager = ClientManager()
retransmission = RetransmissionManager()

sequence_number = 1


def listen_clients():
    global sequence_number

    while True:

        data, addr = sock.recvfrom(4096)

        try:
            message = decrypt_message(data)
        except Exception:
            print("[ERROR] Failed to decrypt packet")
            continue

        parts = message.split("|")

        ptype = parts[0]

        if ptype == "SUB":
            cid = parts[1]
            client_manager.add_client(cid, addr)
            print(f"Client {cid} subscribed")

        elif ptype == "ACK":
            seq = int(parts[1])
            cid = parts[2]

            global total_acks
            total_acks += 1
            retransmission.ack_received(seq, addr)

            if seq in send_times:
                latency = time.time() - send_times[seq]
                print(f"[ACK] Client {cid} | Seq {seq} | Latency: {latency:.4f} sec")
            else:
                print(f"[ACK] Client {cid} | Seq {seq} | Latency: N/A")


def send_notifications():

    global sequence_number

    while True:

        msg = input("Enter notification: ")

        packet = f"NOTIFY|{sequence_number}|{msg}"

        encrypted = encrypt_message(packet)

        clients = client_manager.get_clients()

        send_times[sequence_number] = time.time()

        for cid, addr in clients.items():
            sock.sendto(encrypted, addr)
            retransmission.add_packet(sequence_number, encrypted, addr)

        sequence_number += 1

def performance_monitor():
    global total_acks

    prev_acks = 0

    while True:
        time.sleep(5)

        current_acks = total_acks
        throughput = (current_acks - prev_acks) / 5

        prev_acks = current_acks

        if throughput > 0:
            print(f"\n[PERF] Throughput: {throughput:.2f} msgs/sec (last 5 sec)\n")

def retransmission_loop():

    while True:
        retransmission.check_timeouts(sock)
        time.sleep(1)

threading.Thread(target=performance_monitor, daemon=True).start()
threading.Thread(target=listen_clients, daemon=True).start()
threading.Thread(target=retransmission_loop, daemon=True).start()

send_notifications()