# Tarea Asher Sandi Cordero
# Profesor Luis Adán Gómez Torres

print("Bienvenido al Sistema de Compras.\n"
      "-------------------------------")

# Solicitar datos del cliente
nameC = input("Ingrese el nombre del cliente: ")

# Un bucle para poder repetirlo en algun caso.
while True: 
    
    # Verificar si la cantidad de producto es positivo.
    while True:
        products = int(input("Ingrese la cantidad de productos a comprar: "))
        if products > 0:
            break 
        else:
            print("La cantidad de productos debe ser mayor que 0. Intenta de nuevo.")
            
    print("----------------------------------------------")
    priceList = []

    # Solicita información de cada producto
    for i in range(products):
        print(f"\nProducto #{i + 1}") # ("Producto #" + str(i + 1) + ": "), "f" es formato String.
        productName = input("Nombre del producto: ")
        
        while True: # Verificar si el precio es positivo.
            productPrice = float(input("Precio del producto (en colones): "))
            if productPrice > 0:
                break  
            else:
                print("El precio debe ser mayor que 0. Intenta de nuevo.")
                
        priceList.append(productPrice)
        print("----------------------------------")

    
    print("\nEl cliente lleva", len(priceList), "productos en su compra.")
    
    while True:
        continuar = input("¿Deseas ver el resumen de la compra? (s/n): ").lower()  # Convierte a minúscula
        if continuar in ["s", "n"]:
            break  
        else:
            print("Respuesta inválida. Por favor escriba 's' para sí o 'n' para no.")

    if continuar == "s":
        # Cálculos
        total = sum(priceList)
        average = total / products
        higherP = max(priceList)
        lowerP = min(priceList)

        # Aplicar descuento
        discount = 0

        if total > 20000:
            discount = 0.15
        elif total > 10000:
            discount = 0.10
        else:
            discount = 0

        finalAmount = total - (total * discount)

        #RESULTADOS
        print("\n---------- RESUMEN DE COMPRA ----------")
        print("El Cliente:", nameC.upper())
        print("La lista de precios de los productos:", priceList)
        print("El precio más alto:", higherP)
        print("El precio más bajo:", lowerP)
        print("Total de la compra:", total)
        print("El promedio de precios:", average)
        print("El descuento aplicado:", int(discount * 100), "%")
        print("Total a pagar:", finalAmount)
        print("\n---------Gracias por su compra. ¡Vuelva pronto!---------")
        print("------------------------------------------")
        break
    else:
        print("\nCompra cancelada. Puedes volver a ingresar los productos.\n")