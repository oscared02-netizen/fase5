"""Estudiante: Oscar Eduardo Coronado Cely
Grupo:414
Programa: horario semanal de equipo
Codigo Fuente: Autoria propia"""

equipo = [
    ["oscar", 8, 8, 8, 9, 8],
    ["sol  ", 7, 9, 8, 6, 7],
    ["maria", 8, 9, 9, 8, 8],
    ["carlo", 9, 6, 7, 8, 9]
]

def jornada_semanal (equipo, umbral= 40):
    for recurso in equipo:
        nombre = recurso[0]
        horas = recurso[1:]
        total_horas = sum(horas)

        if total_horas > umbral:
            clasificarlo = "sobretiempo"
        else:     
            clasificarlo = "horario estandar"

        print(f"{nombre}: {total_horas} horas - {clasificarlo}")

jornada_semanal(equipo)
input(" << presione enter para salir >>", )