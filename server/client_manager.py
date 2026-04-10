import threading

class ClientManager:
    def __init__(self):
        self.clients = {}
        self._lock = threading.Lock()

    def add_client(self, client_id, addr):
        with self._lock:
            self.clients[client_id] = addr

    def get_clients(self):
        with self._lock:
            return dict(self.clients)  
        
#using locks to avoid race conditions.