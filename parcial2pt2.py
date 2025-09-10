class Pedido:

    def __init__(self):
        self.cargar_pedidos()

    def cargar_pedidos(self):
        pass

class AgregrarPedido:
    pedidos={}
    def __init__(self, nombre_cliente, producto, cantidad, prioridad):
        self.nombre_cliente=nombre_cliente
        self.producto=producto
        self.cantidad=cantidad
        self.prioridad=prioridad

        AgregrarPedido.pedidos[nombre_cliente]={
            "producto":producto,
            "cantidad":cantidad,
            "prioridad":prioridad
        }

class Mostrar:
    @staticmethod
    def mostrar_pedidos(pedidos):
        for nombre_cliente,pedido in AgregrarPedido.pedidos.items():
            print(nombre_cliente)
            print(f"Producto:{pedido["producto"]}")
            print(f"Cantidad:{pedido["cantidad"]}")
            print(f"Prioridad:{pedido["prioridad"]}")

pedido = Pedido()
opcion=0
while opcion!=3:
    try:
        print("[1]Hacer un pedido")
        print("[2] Mostrar pedidos")
        print("[3] Salir")
        opcion=int(input("Elija una opcion: "))
        if opcion in [1,2,3]:
            match opcion:
                case 1:
                    nombre_cliente=input("Nombre del comprador: ")
                    producto=input("Produto  que se comprara: ")
                    cantidad=input("Cantidad que desea comprar: ")
                    prioridad=input("Seleccione una prioridad (1. Urgente) (2. Normal)")
                    if prioridad=="1":
                        prioridad="Urgente"
                        AgregrarPedido=(nombre_cliente, producto, cantidad, prioridad)
                    elif prioridad=="2":
                        prioridad="Normal"
                        AgregrarPedido = (nombre_cliente, producto, cantidad, prioridad)
                case 2:
                    Mostrar.mostrar_pedidos()
        else:
            print("Opcion no valida")
    except ValueError:
        print("Opcion no valida")
    if opcion!=3:
        print("Presione ENTER para elejir otra opción")
        input()

