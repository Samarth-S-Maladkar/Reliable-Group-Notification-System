import random

class PacketLossSimulator:
    def __init__(self, loss_rate=0.2):
        self.loss_rate = loss_rate  

    def should_drop(self):
        return random.random() < self.loss_rate
    

"""Packet loss was simulated using a probabilistic model where acknowledgments were randomly dropped at the client side.
 The retransmission mechanism successfully detects missing acknowledgments and resends packets, ensuring reliable communication over UDP"""