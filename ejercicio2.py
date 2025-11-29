#limpiar terminal 
import os 
def limpiar_terminal(): 
    os.system("cls") 
limpiar_terminal()

from abc import ABC, abstractmethod
from datetime import date

class Medicamento(ABC):
    

    def __init__(self, nombre:str, codigo:str, precio:float, stock_actual:int, fecha_vencimiento:date, stock_minimo:int=5):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__precio = max(0, precio)
        self.__stock_actual = max(0, stock_actual)
        self.__fecha_vencimiento = fecha_vencimiento
        self._stock_minimo = stock_minimo

    # Encapsulamiento
    def agregar_stock(self, cantidad:int):
        if cantidad > 0:
            self.__stock_actual += cantidad

    def vender(self, cantidad:int):
        if cantidad <= 0:
            return False
        if cantidad > self.__stock_actual:
            return False
        self.__stock_actual -= cantidad
        return True

    @property
    def stock(self):
        return self.__stock_actual

    @property
    def nombre(self):
        return self.__nombre

    # Metodo privado
    def __calcular_descuento(self):
        return 0.05 if self.__fecha_vencimiento <= date.today().replace(year=date.today().year+1) else 0

    def verificar_stock(self):
        return self.__stock_actual <= self._stock_minimo

    @abstractmethod
    def requiere_autorizacion(self):
        pass

    @abstractmethod
    def calcular_precio_venta(self):
        pass

    def __str__(self):
        return f"{self.__nombre} (Codigo: {self.__codigo}) - Stock: {self.__stock_actual}"


# herencia y polimorfismo
class MedicamentoGenerico(Medicamento):
    def __init__(self, nombre, codigo, precio, stock, venc, principio_activo, laboratorio):
        super().__init__(nombre, codigo, precio, stock, venc)
        self.principio_activo = principio_activo
        self.laboratorio = laboratorio

    def requiere_autorizacion(self):
        return False

    def calcular_precio_venta(self):
        return self._Medicamento__precio * 1.10  


class MedicamentoDeMarca(Medicamento):
    def __init__(self, nombre, codigo, precio, stock, venc, marca_registrada, patente):
        super().__init__(nombre, codigo, precio, stock, venc)
        self.marca_registrada = marca_registrada
        self.patente = patente

    def requiere_autorizacion(self):
        return False

    def calcular_precio_venta(self):
        return self._Medicamento__precio * 1.40  


class MedicamentoControlado(Medicamento):
    def __init__(self, nombre, codigo, precio, stock, venc, clasificacion, requiere_receta_especial):
        super().__init__(nombre, codigo, precio, stock, venc)
        self.clasificacion = clasificacion
        self.requiere_receta_especial = requiere_receta_especial

    def requiere_autorizacion(self):
        return True

    def calcular_precio_venta(self):
        return self._Medicamento__precio * 1.20  


class MedicamentoExperimental(Medicamento):
    def __init__(self, nombre, codigo, precio, stock, venc, fase_prueba, autorizacion_especial):
        super().__init__(nombre, codigo, precio, stock, venc)
        self.fase_prueba = fase_prueba
        self.autorizacion_especial = autorizacion_especial

    def requiere_autorizacion(self):
        return True

    def calcular_precio_venta(self):
        return self._Medicamento__precio * 2.00  


# Archivo de prueba
if __name__ == "__main__":
    meds = [
        MedicamentoGenerico("Paracetamol", "G001", 5000, 10, date(2026,5,10), "Acetaminofen", "Genfar"),
        MedicamentoDeMarca("Advil", "M101", 18000, 7, date(2027,3,1), "Pfizer", "XYZ"),
        MedicamentoControlado("Morfina", "C555", 30000, 3, date(2025,12,12), "Opioide", True),
        MedicamentoExperimental("VacunaX", "E900", 150000, 2, date(2026,6,6), "Fase 2", True)
    ]

    for m in meds:
        print(m)
        print("Precio venta:", m.calcular_precio_venta())
        print("Requiere autorización:", m.requiere_autorizacion())
        print("Stock bajo?:", m.verificar_stock())
        print("-------------------------")

