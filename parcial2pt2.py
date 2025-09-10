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
                    elif prioridad=="2":
                        prioridad="Normal"

        else:
            print("Opcion no valida")
    except ValueError:
        print("Opcion no valida")
    if opcion!=3:
        print("Presione ENTER para elejir otra opción")
        input()

