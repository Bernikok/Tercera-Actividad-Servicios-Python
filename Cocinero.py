import threading
import time
import random

class Cocinero(threading.Thread):
    def __init__(self, nombre, pedidos, lock):
        super().__init__(name=nombre)
        self.pedidos = pedidos
        self.lock = lock

    def run(self):
        while True:
            self.lock.acquire()
            if self.pedidos:
                pedido = self.pedidos.pop(0)
                self.lock.release()
                self.preparar_pedido(pedido)
            else:
                self.lock.release()
                break

    def preparar_pedido(self, pedido):
        print(f"{self.name} está preparando {pedido}")
        time.sleep(random.uniform(1, 3))

        self.lock.acquire()
        with open("log_pedidos.txt", "a", encoding="utf-8") as f:
            f.write(f"{self.name} preparó {pedido}\n")
        self.lock.release()

        print(f"{self.name} terminó {pedido}")
