"""
Simulación de ingreso de pacientes y cálculo de costos/prioridades
"""

from datetime import datetime
from gestion_pacientes import (
    PacienteEmergencia,
    PacienteConsulta,
    PacienteHospitalizado,
    PacienteCirugia
)

# Crear pacientes
p1 = PacienteEmergencia("Laura", "EM001", 35, "O+", ["penicilina"], 5, datetime.now(), True)
p2 = PacienteEmergencia("Carlos", "EM002", 50, "A-", [], 4, datetime.now(), False)

p3 = PacienteConsulta("Ana", "CO001", 28, "B+", [], "Dolor de cabeza", "Dr. Ruiz", datetime(2025, 11, 30))
p4 = PacienteConsulta("Luis", "CO002", 40, "AB-", ["ibuprofeno"], "Chequeo general", "Dra. Gómez", datetime(2025, 12, 1))

p5 = PacienteHospitalizado("Marta", "HO001", 65, "O-", [], 5, "privada", "Tratamiento respiratorio")
p6 = PacienteHospitalizado("Jorge", "HO002", 70, "A+", ["latex"], 3, "compartida", "Recuperación postoperatoria")

p7 = PacienteCirugia("Sofía", "CI001", 45, "B-", [], "Bypass", "Dr. Pérez", "Dr. León", 4)
p8 = PacienteCirugia("Tomás", "CI002", 60, "AB+", ["aspirina"], "Rodilla", "Dra. Ríos", "Dr. Mejía", 2)

# Lista general
pacientes = [p1, p2, p3, p4, p5, p6, p7, p8]

# Mostrar información y calcular costos
print("*** LISTA DE PACIENTES ***\n")
costo_total = 0
for paciente in pacientes:
    print(paciente)
    print("Prioridad:", paciente.obtener_prioridad())
    print("Costo atención:", paciente.calcular_costo_atencion())
    print("Historial:", paciente.get_historial())
    print("-"*40)
    costo_total += paciente.calcular_costo_atencion()

# Ordenar por prioridad (mayor primero)
ordenados = sorted(pacientes, key=lambda p: p.obtener_prioridad(), reverse=True)

print("\n--- PACIENTES ORDENADOS POR PRIORIDAD ---\n")
for paciente in ordenados:
    print(f"{paciente} → Prioridad: {paciente.obtener_prioridad()}")

print("\n Costo total de atención:", costo_total)
