import time

class RetransmissionManager:

    def __init__(self):
        # key = (seq, addr)
        self.unacked = {}

    def add_packet(self, seq, packet, addr):
        self.unacked[(seq, addr)] = (packet, time.time())

    def ack_received(self, seq, addr):
        key = (seq, addr)
        if key in self.unacked:
            del self.unacked[key]

    def check_timeouts(self, sock):
        now = time.time()

        for key in list(self.unacked.keys()):
            seq, addr = key
            packet, t = self.unacked[key]

            if now - t > 3:
                print(f"[RETRANS] Resending seq {seq} to {addr}")
                sock.sendto(packet, addr)

                # update timestamp
                self.unacked[key] = (packet, now)