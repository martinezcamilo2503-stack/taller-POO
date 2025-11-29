#limpiar terminal
import os
def limpiar_terminal():
    os.system("cls")
limpiar_terminal()

from abc import ABC, abstractmethod
from datetime import date

class EmpleadoHospital(ABC):
    """
    Clase base abstracta para representar al personal del hospital.
    Aplica abstracción, encapsulamiento y define métodos comunes
    """

    def __init__(self, nombre, cedula, fecha_ingreso, salario_base):
        """
        Inicializa los atributos comunes del empleado
        """
        self.__nombre = nombre
        self.__cedula = cedula
        self.__fecha_ingreso = fecha_ingreso
        self.__salario_base = self.__validar_salario(salario_base)
        self._turnos = []
        self._historial = []

    def __validar_salario(self, salario):
        """
        Valida que el salario base sea positivo
        """
        if salario < 0:
            raise ValueError("El salario debe ser positivo")
        return salario

    def __calcular_bonus(self):
        """
        Calcula bonificaciones por antigüedad
        """
        años = date.today().year - self.__fecha_ingreso.year
        return años * 120

    def asignar_turno(self, turno):
        """
        Asigna un turno al empleado.
        """
        self._turnos.append(turno)

    def get_salario_base(self):
        """
        Devuelve el salario base del empleado
        """
        return self.__salario_base

    def _get_bonus(self):
        """
        Permite acceder a las bonificaciones desde clases hijas
        """
        return self.__calcular_bonus()

    @abstractmethod
    def calcular_pago_mensual(self):
        """
        Método abstracto para calcular el salario mensual
        """
        pass

    @abstractmethod
    def rol_profesional(self):
        """
        Método abstracto para obtener el rol o especialidad del empleado
        """
        pass

    def __str__(self):
        """
        Representación en texto del empleado
        """
        return f"{self.__nombre} ({self.__cedula}) - Ingreso: {self.__fecha_ingreso}"


class MedicoGeneral(EmpleadoHospital):
    """
    Representa a un médico general del hospital
    Hereda de EmpleadoHospital e implementa cálculo de salario y rol
    """

    def __init__(self, nombre, cedula, fecha_ingreso, salario_base, pacientes_dia, tarifa_consulta):
        super().__init__(nombre, cedula, fecha_ingreso, salario_base)
        self.pacientes_dia = pacientes_dia
        self.tarifa_consulta = tarifa_consulta

    def calcular_pago_mensual(self):
        """
        Calcula el salario mensual del médico general
        Incluye salario base, honorarios por paciente y bonificaciones
        """
        return self.get_salario_base() + (self.pacientes_dia * self.tarifa_consulta * 30) + self._get_bonus()

    def rol_profesional(self):
        """
        Devuelve el rol profesional del médico
        """
        return "Médico General"

    def atender(self):
        """
        Simula la atención de un paciente
        """
        return "Realiza consulta médica general"


class EspecialistaMedico(EmpleadoHospital):
    """
    Representa a un médico especialista del hospital
    """

    def __init__(self, nombre, cedula, fecha_ingreso, salario_base, campo, experiencia, tarifa_especialidad):
        super().__init__(nombre, cedula, fecha_ingreso, salario_base)
        self.campo = campo
        self.experiencia = experiencia
        self.tarifa_especialidad = tarifa_especialidad

    def calcular_pago_mensual(self):
        """
        Calcula el salario mensual del especialista
        Incluye salario base, experiencia y bonificaciones
        """
        return self.get_salario_base() + (self.experiencia * self.tarifa_especialidad) + self._get_bonus()

    def rol_profesional(self):
        """
        Devuelve el campo de especialidad del médico
        """
        return f"Especialista en {self.campo}"

    def atender(self):
        """
        Simula la atención especializada de un paciente
        """
        return f"Atiende casos especializados en {self.campo}"


class Enfermeria(EmpleadoHospital):
    """
    Representa a un enfermero o enfermera del hospital
    """

    def __init__(self, nombre, cedula, fecha_ingreso, salario_base, categoria, horario):
        super().__init__(nombre, cedula, fecha_ingreso, salario_base)
        self.categoria = categoria
        self.horario = horario

    def calcular_pago_mensual(self):
        """
        Calcula el salario mensual del personal de enfermería
        Incluye salario base, nivel y bonificaciones
        """
        extra = 400 if self.categoria == "jefe" else 150
        return self.get_salario_base() + extra + self._get_bonus()

    def rol_profesional(self):
        """
        Devuelve la categoría del enfermero
        """
        return f"Enfermero/a {self.categoria}"

    def atender(self):
        """
        Simula el cuidado de pacientes según turno
        """
        return f"Cuida pacientes en turno {self.horario}"


class TecnicoApoyo(EmpleadoHospital):
    """
    Representa a un técnico de apoyo hospitalario
    """

    def __init__(self, nombre, cedula, fecha_ingreso, salario_base, departamento, certificados):
        super().__init__(nombre, cedula, fecha_ingreso, salario_base)
        self.departamento = departamento
        self.certificados = certificados

    def calcular_pago_mensual(self):
        """
        Calcula el salario mensual del técnico
        Incluye salario base, certificaciones y bonificaciones
        """
        return self.get_salario_base() + (len(self.certificados) * 100) + self._get_bonus()

    def rol_profesional(self):
        """
        Devuelve el área técnica del técnico
        """
        return f"Técnico en {self.departamento}"

    def atender(self):
        """
        Simula el apoyo técnico en su área
        """
        return f"Apoya en área técnica: {self.departamento}"
