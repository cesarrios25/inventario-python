while True:

    # Solicitar ingreso de datos al usuario
    nombre = input("Ingresar un producto o 's' para salir: ")
    
    # Verificar si el usuario desea salir
    if nombre.lower() == 's':
        print("-------- Saliste --------")
        break
    
    while True:
        try:
        # Solicitar precio y cantidad (si se ingresan letras, el programa se detiene con error)
            precio = float(input("Ingresar precio: "))
            break
        except ValueError:
            print("Ingresa un dato correcto")
    
    while True:
        try:
            cantidad = int(input("Ingresar cantidad: "))
            break
        except ValueError:
            print("Ingresa un dato correcto")
    
    # Calcular el costo total
    costoTotal = precio * cantidad
    
    # Mostrar resultados
    print("----------")
    print(f"Producto: {nombre}")
    print(f"Precio unitario: {precio}")
    print(f"Cantidad: {cantidad}")
    print(f"Precio total: {costoTotal}")
    print("----------")

