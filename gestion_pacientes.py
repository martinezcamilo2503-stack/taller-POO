from abc import ABC, abstractmethod
from datetime import datetime

class Paciente(ABC):
    """
    Clase abstracta que representa a un paciente
    Aplica abstracción, encapsulamiento y define métodos comunes
    """

    def __init__(self, nombre, cedula, edad, tipo_sangre, alergias):
        """
        Inicializa los datos básicos del paciente
        """
        self.__nombre = nombre
        self.__cedula = cedula
        self.__edad = self.__validar_edad(edad)
        self.__tipo_sangre = tipo_sangre
        self.__alergias = alergias
        self._historial_clinico = []

    def __validar_edad(self, edad):
        """
        Valida que la edad sea positiva
        """
        if edad < 0:
            raise ValueError("La edad debe ser positiva")
        return edad

    def __verificar_seguro(self):
        """
        Simula verificación de seguro médico
        """
        return True  # simplificado para este ejemplo

    def agregar_atencion(self, descripcion):
        """
        Agrega una atención al historial clínico
        """
        self._historial_clinico.append(descripcion)

    def get_historial(self):
        """
        Devuelve el historial clínico
        """
        return self._historial_clinico

    @abstractmethod
    def calcular_costo_atencion(self):
        """
        Método abstracto para calcular el costo de atención
        """
        pass

    @abstractmethod
    def obtener_prioridad(self):
        """
        Método abstracto para obtener la prioridad del paciente
        """
        pass

    def __str__(self):
        """
        Representación textual del paciente
        """
        return f"{self.__nombre} ({self.__cedula}) - Edad: {self.__edad}"
    

#CLASES HIJAS

class PacienteEmergencia(Paciente):
    """
    Paciente que ingresa por emergencia
    """

    def __init__(self, nombre, cedula, edad, tipo_sangre, alergias, nivel_urgencia, hora_ingreso, requiere_cirugia):
        super().__init__(nombre, cedula, edad, tipo_sangre, alergias)
        self.nivel_urgencia = nivel_urgencia
        self.hora_ingreso = hora_ingreso
        self.requiere_cirugia = requiere_cirugia

    def calcular_costo_atencion(self):
        """
        Costo alto por atención urgente
        """
        base = 1000
        if self.requiere_cirugia:
            base += 2000
        return base

    def obtener_prioridad(self):
        """
        Prioridad alta según nivel de urgencia
        """
        return min(5, self.nivel_urgencia)


class PacienteConsulta(Paciente):
    """
    Paciente que ingresa por consulta externa
    """

    def __init__(self, nombre, cedula, edad, tipo_sangre, alergias, motivo_consulta, doctor_asignado, fecha_cita):
        super().__init__(nombre, cedula, edad, tipo_sangre, alergias)
        self.motivo_consulta = motivo_consulta
        self.doctor_asignado = doctor_asignado
        self.fecha_cita = fecha_cita

    def calcular_costo_atencion(self):
        """
        Costo bajo por consulta
        """
        return 200

    def obtener_prioridad(self):
        """
        Prioridad baja
        """
        return 1


class PacienteHospitalizado(Paciente):
    """
    Paciente que permanece hospitalizado
    """

    def __init__(self, nombre, cedula, edad, tipo_sangre, alergias, num_dias, tipo_habitacion, tratamiento):
        super().__init__(nombre, cedula, edad, tipo_sangre, alergias)
        self.num_dias = num_dias
        self.tipo_habitacion = tipo_habitacion
        self.tratamiento = tratamiento

    def calcular_costo_atencion(self):
        """
        Costo por día de hospitalización
        """
        tarifa = 500 if self.tipo_habitacion == "compartida" else 1000
        return self.num_dias * tarifa

    def obtener_prioridad(self):
        """
        Prioridad media
        """
        return 3


class PacienteCirugia(Paciente):
    """
    Paciente que requiere cirugía programada
    """

    def __init__(self, nombre, cedula, edad, tipo_sangre, alergias, tipo_cirugia, cirujano, anestesiologo, tiempo_estimado):
        super().__init__(nombre, cedula, edad, tipo_sangre, alergias)
        self.tipo_cirugia = tipo_cirugia
        self.cirujano = cirujano
        self.anestesiologo = anestesiologo
        self.tiempo_estimado = tiempo_estimado

    def calcular_costo_atencion(self):
        """
        Costo muy alto por cirugía
        """
        return 5000 + (self.tiempo_estimado * 300)

    def obtener_prioridad(self):
        """
        Prioridad alta pero no urgente
        """
        return 4
