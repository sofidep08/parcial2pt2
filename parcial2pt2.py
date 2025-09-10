class Pedido:
    def __init__(self):
        self.cargar_pedidos()
    def cargar_pedidos(self):
        try:
            with open("pedidos.txt","r",encoding="utf-8") as archivo:
                for linea in archivo:
                    linea=linea.strip()
                    if linea:
                        nombre_cliente,producto,cantidad,prioridad = linea.split(":")
                        AgregrarPedido.pedidos[nombre_cliente] ={
                            "producto":producto,
                            "cantidad":cantidad,
                            "prioridad":prioridad
                        }
            print("Pedidos importados desde pedidos.txt")
        except FileNotFoundError:
            print("El archivo pedidos.txt no existe, se creara despues de guardar")

class AgregrarPedido:
    pedidos = {}
    def __init__(self,nombre_cliente,producto,cantidad,prioridad):
        self.nombre_cliente = nombre_cliente
        self.producto = producto
        self.cantidad = cantidad
        self.prioridad = prioridad

        AgregrarPedido.pedidos[nombre_cliente]={
            "producto":producto,
            "cantidad":cantidad,
            "prioridad":prioridad
        }
        AgregrarPedido.guardar_pedidos()
    @staticmethod
    def guardar_pedidos():
        with open("pedidos.txt","w",encoding="utf-8") as archivo:
            for nombre_cliente, pedido in AgregrarPedido.pedidos.items():
                archivo.write(f"Cliente: {nombre_cliente}: Producto: {pedido['producto']}: Cantidad:{pedido['cantidad']}: Prioridad:{pedido['prioridad']}")


class Mostrar:
    @staticmethod
    def mostrar_pedidos():
        for nombre_cliente,desplegar in AgregrarPedido.pedidos.items():
            print(nombre_cliente)
            print(f"Producto:{desplegar["producto"]}")
            print(f"Cantidad:{desplegar["cantidad"]}")
            print(f"Prioridad:{desplegar["prioridad"]}")

pedido = Pedido()
opcion=0
while opcion!=3:
    try:
        print("[1] Hacer un pedido")
        print("[2] Mostrar pedidos")
        print("[3] Salir")
        opcion=int(input("Elija una opción: "))
        if opcion in [1,2,3]:
            match opcion:
                case 1:
                    while True:
                        nombre_cliente=input("\nNombre del comprador: ")
                        producto=input("Producto  que se comprara: ")
                        cantidad=int(input("Cantidad que desea comprar: "))
                        prioridad=input("Seleccione una prioridad (1. Urgente) (2. Normal): ")
                        if prioridad=="1":
                            prioridad= "Urgente"
                            guardar=AgregrarPedido(nombre_cliente, producto, cantidad, prioridad)
                            print("Pedido guardado como URGENTE")
                            break
                        elif prioridad=="2":
                            prioridad="Normal"
                            guardar = AgregrarPedido(nombre_cliente, producto, cantidad, prioridad)
                            print("Pedido guardado como NORMAL")
                            break
                        else:
                            print("Opcion invalida")
                case 2:
                    Mostrar.mostrar_pedidos()
                case 3:
                    print("Saliendo del menu...")
        else:
            print("Opcion no valida")
    except ValueError:
        print("Ingrese unicamente numeros")
    if opcion!=3:
        print("Presione ENTER para elejir otra opción")
        input()

