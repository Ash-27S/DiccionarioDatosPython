estudiantes = []

estudiantes.append({"nombre": "Fiorella", "edad": 36, "nota": 97})
estudiantes.append({"nombre": "Asher", "edad": 20, "nota": 59})

mejorEst= estudiantes[0]

for estudiante in estudiantes:
    if estudiante["nota"] > mejorEst["nota"]:
        mejorEst = estudiante

print("El estudiante con la nota mas alta de la clase es:", mejorEst["nombre"],"con la nota de:" , mejorEst["nota"])
