input = [
["Jacky",  8, 8, 10, 9, 8],
["Tom",    9, 7, 8, 6, 10],
["John",   9, 6, 8, 10, 7],
["Mary",   8, 9, 10, 8, 9]
        ]

def calcularHoras(input):
    nombres = input[0]
    horas = input[1:]
    totalHoras = sum(horas)

    if totalHoras > 40:
        clasificación = "sobretiempo"
    elif totalHoras <= 40:
        clasificación = "Horario estandar"
    return nombres, totalHoras, clasificación

print("Reporte semanal de horas trabajadas:")
for resultado in input:
    nombre, totalHoras, clasificación = calcularHoras(resultado)
    print(f"Nombre  = {nombre}") 
    print(f"Total Horas = {totalHoras}")
    print(f"Clasificación = {clasificación}")
    print("----------------//----------------")

