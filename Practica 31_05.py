# productos.py

def agregar(lista, producto):
    if producto.strip() == "":
        return lista, "No se puede agregar un producto vacío."
    nueva = lista.copy()
    nueva.append(producto)
    return nueva, f"Producto '{producto}' agregado."

def eliminar(lista, producto):
    if producto not in lista:
        return lista, "Ese producto no está en la lista."
    nueva = lista.copy()
    nueva.remove(producto)
    return nueva, f"Producto '{producto}' eliminado."

def mostrar(lista):
    if not lista:
        return "La lista está vacía."
    texto = "Productos actuales:\n" + "\n".join(f"- {p}" for p in lista)
    return texto

def ordenar(lista):
    return sorted(lista)


# app.py

from datetime import datetime

def mostrar_fecha():
    ahora = datetime.now()
    return ahora.strftime("%d/%m/%Y %H:%M:%S")

def menu():
    productos = []

    while True:
        print("\n--- Menú ---")
        print("1. Agregar producto")
        print("2. Eliminar producto")
        print("3. Mostrar productos")
        print("4. Mostrar productos ordenados")
        print("5. Salir")

        opcion = input("Elegí una opción: ").strip()
        print(f"[{mostrar_fecha()}]")

        if opcion == "1":
            nombre = input("Producto a agregar: ").strip()
            productos, mensaje = agregar(productos, nombre)
            print(mensaje)
        elif opcion == "2":
            nombre = input("Producto a eliminar: ").strip()
            productos, mensaje = eliminar(productos, nombre)
            print(mensaje)
        elif opcion == "3":
            print(mostrar(productos))
        elif opcion == "4":
            ordenados = ordenar(productos)
            print(mostrar(ordenados))
        elif opcion == "5":
            print("¡Hasta la próxima!")
            break
        else:
            print("Opción inválida.")

# Ejecutamos el programa
menu()

