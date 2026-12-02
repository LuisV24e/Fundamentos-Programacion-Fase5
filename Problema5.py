
# Problema 5 - Horas laborales semanales

empleados = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Maria", 9, 8, 9, 8, 10],
    ["Andres", 7, 8, 8, 7, 8],
    ["Pedro", 9, 9, 8, 9, 8]
]

def calcular_jornada(horas):
    total = sum(horas)
    if total > 40:
        jornada = "Sobretiempo"
    else:
        jornada = "Horario estándar"
    return total, jornada

print("REPORTE DE HORAS SEMANALES")

for empleado in empleados:
    total, jornada = calcular_jornada(empleado[1:])
    print(empleado[0], "-", total, "horas -", jornada)
