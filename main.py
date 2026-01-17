"""
Tarea: Aplicación de Conceptos de POO en Python

Conceptos utilizados:
- Clase
- Objeto
- Herencia
- Encapsulación
- Polimorfismo
"""
class Empleado:
    def __init__(self, nombre, salario_base):
        self.nombre = nombre
        self.__salario_base = salario_base
    def get_salario_base(self):
        return self.__salario_base

    def set_salario_base(self, nuevo_salario):
        if nuevo_salario >= 0:
            self.__salario_base = nuevo_salario
        else:
            print("El salario no puede ser negativo")

    def calcular_salario(self):
        return self.__salario_base

    def mostrar_info(self):
        print(f"Empleado: {self.nombre} | Salario: ${self.calcular_salario():.2f}")
class EmpleadoConBono(Empleado):
    def __init__(self, nombre, salario_base, bono):
        super().__init__(nombre, salario_base)
        self.bono = bono
    def calcular_salario(self):
        return self.get_salario_base() + self.bono

    def mostrar_info(self):
        print(f"Empleado con Bono: {self.nombre} | Salario: ${self.calcular_salario():.2f}")
def mostrar_salarios(empleados):
    print("\n--- LISTA DE SALARIOS ---")
    for emp in empleados:
        emp.mostrar_info()
if __name__ == "__main__":
    empleado1 = Empleado("Jefferson  Galeas", 500)
    empleado2 = EmpleadoConBono("Kevin Sanchez", 600, 150)
    empleado1.set_salario_base(550)
    lista_empleados = [empleado1, empleado2]
    mostrar_salarios(lista_empleados)
