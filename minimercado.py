#Minimercado
productos = []
total = 0
while True:
    print("\n--- MINIMERCADO ---")
    print("1. Agregar producto")
    print("2. Ver total")
    print("3. Salir")
    opcion = input("Elegí una opción: ")
    if opcion == "1":
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio: "))
        productos.append({"nombre": nombre, "precio": precio})
        total += precio
        print(f"✔ {nombre} agregado — ${precio:.2f}")
    elif opcion == "2":
        if len(productos) == 0:
            print("No hay productos aún.")
        else:
            print("\n--- LISTA DE COMPRAS ---")
            for p in productos:
                print(f"  {p['nombre']} → ${p['precio']:.2f}")
            print(f"  TOTAL: ${total:.2f}")
    elif opcion == "3":
        print(f"\n¡Gracias! Total a pagar: ${total:.2f}")
        break
    else:
        print("Opción no válida, intentá de nuevo.")