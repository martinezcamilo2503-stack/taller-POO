#limpiar terminal 
import os 
def limpiar_terminal(): 
    os.system("cls") 
limpiar_terminal()

from abc import ABC, abstractmethod
from datetime import datetime



class CitaMedica(ABC):
    # clase base para citas medicas

    def __init__(self, fecha: str, hora: str, paciente: str, medico: str, duracion: int = 30):

        # validacion de fecha y hora
        try:
            datetime.strptime(fecha, "%Y-%m-%d")
            datetime.strptime(hora, "%H:%M")
        except:
            raise ValueError("Formato incorrecto de fecha u hora")

        self.__fecha = fecha
        self.__hora = hora
        self.__paciente = paciente
        self.__medico = medico
        self.__estado = "Programada"  # Estado privado
        self._duracion_minutos = duracion
        self._historial = []  # Historial protegido

    # encapsulamiento
    def cambiar_estado(self, nuevo_estado: str):
        # cambia el estado de la cita
        estados_validos = ["Programada", "Confirmada", "Cancelada", "Realizada"]
        if nuevo_estado not in estados_validos:
            raise ValueError("Estado inválido.")
        self.__estado = nuevo_estado

    def obtener_estado(self):
        return self.__estado

    # metodo privado
    def __verificar_disponibilidad(self):
        # verificar si hay cita para agendar
        return True

    def esta_disponible(self):
        return self.__verificar_disponibilidad()

    def registrar_historial(self, nota: str):
        self._historial.append(nota)

    # metodos abstractos
    @abstractmethod
    def validar_requisitos(self):
        pass

    @abstractmethod
    def calcular_costo(self):
        pass

    def __str__(self):
        return (
            f"Cita: {self.__fecha} {self.__hora} | "
            f"Paciente: {self.__paciente} | Medico: {self.__medico} | Estado: {self.__estado}"
        )



# clases hijas


class ConsultaGeneral(CitaMedica):
    # consulta médica general

    def __init__(self, fecha, hora, paciente, medico, motivo: str, primera_vez: bool):
        super().__init__(fecha, hora, paciente, medico, 20)
        self.motivo = motivo
        self.primera_vez = primera_vez

    def validar_requisitos(self):
        return True  # No requiere preparación

    def calcular_costo(self):
        return 50000 if self.primera_vez else 30000


class ExamenDiagnostico(CitaMedica):
    # examen de rayos x

    def __init__(self, fecha, hora, paciente, medico, tipo_examen: str, requiere_preparacion: bool, equipo_necesario: str):
        super().__init__(fecha, hora, paciente, medico, 40)
        self.tipo_examen = tipo_examen
        self.requiere_preparacion = requiere_preparacion
        self.equipo_necesario = equipo_necesario

    def validar_requisitos(self):
        return not self.requiere_preparacion

    def calcular_costo(self):
        return 120000


class ProcedimientoMenor(CitaMedica):
    #sutura

    def __init__(self, fecha, hora, paciente, medico, tipo_procedimiento: str, anestesia_local: bool):
        super().__init__(fecha, hora, paciente, medico, 60)
        self.tipo_procedimiento = tipo_procedimiento
        self.anestesia_local = anestesia_local

    def validar_requisitos(self):
        #requiere ayuno
        return True

    def calcular_costo(self):
        return 300000


class CirugiaProgramada(CitaMedica):
    # cirugia programada

    def __init__(self, fecha, hora, paciente, medico, tipo_cirugia: str, equipo_medico: list, sala_operaciones: int):
        super().__init__(fecha, hora, paciente, medico, 180)
        self.tipo_cirugia = tipo_cirugia
        self.equipo_medico = equipo_medico
        self.sala_operaciones = sala_operaciones

    def validar_requisitos(self):
    # al menos 3 profesionales
        return len(self.equipo_medico) >= 3

    def calcular_costo(self):
        return 5000000




if __name__ == "__main__":

    print("\n********* AGENDA SEMANAL *********\n")

    agenda = [
        ConsultaGeneral("2025-03-01", "09:00", "Juan Camilo", "Dr. Marin", "Dolor de cabeza", True),
        ExamenDiagnostico("2025-03-01", "10:00", "Ana Ruiz", "Dr. Meneses", "Rayos X", False, "RX-200"),
        ProcedimientoMenor("2025-03-02", "11:00", "Luis Torres", "Dr. House", "Extracción lunar", True),
        CirugiaProgramada("2025-03-03", "06:00", "Gray Vega", "Dr. Gray's", "Bypass", ["Cirujano", "Anestesiólogo", "Enfermera"], 2),
    ]

    reporte_ingresos = {}

    for cita in agenda:
        print(cita)

        tipo = type(cita).__name__

        if tipo not in reporte_ingresos:
            reporte_ingresos[tipo] = 0

        if cita.validar_requisitos():
            costo = cita.calcular_costo()
            reporte_ingresos[tipo] += costo
            print(f"Requisitos válidos | Costo: ${costo:,}")
        else:
            print("No cumple requisitos")

        print()

    print("\n********* REPORTE DE INGRESOS *********\n")
    for tipo, total in reporte_ingresos.items():
        print(f"{tipo}: ${total:,}")

    print("\n***************************************\n")
