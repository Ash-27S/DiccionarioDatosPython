frut = ["manzana","banana", "banana"] #Lista de frutas

print(frut[0]) # Imprime "manzana"

frut.append("uva") # Agrega "uva" al final de la lista  

print(len(frut) ) # Imprime la longitud de la lista

frut.count("banana") # Cuenta cuantas veces aparece "Banana" en la lista

print("Hay", frut.count("banana"), "bananas en la lista" ) # Imprime el conteo de "banana"

frut.insert(1, "naranja") # Inserta "naranja en la posicion 1

print(frut) # Imprime la lista actualizada