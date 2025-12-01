from Pedido import Pedido
from Cocinero import Cocinero
import threading

def main():
    pedidos = [
        Pedido(1, "Paella"),
        Pedido(2, "Pizza Margarita"),
        Pedido(3, "Hamburguesa"),
        Pedido(4, "Sushi"),
        Pedido(5, "Tacos"),
        Pedido(6, "Ensalada César")
    ]

    lock = threading.Lock()

    cocineros = [
        Cocinero("Cocinero 1", pedidos, lock),
        Cocinero("Cocinero 2", pedidos, lock),
        Cocinero("Cocinero 3", pedidos, lock)
    ]

    for c in cocineros:
        c.start()

    for c in cocineros:
        c.join()

    print("Todos los pedidos han sido procesados.")

if __name__ == "__main__":
    main()
