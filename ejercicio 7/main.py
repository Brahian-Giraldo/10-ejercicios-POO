from empleado import Empleado
from empleadoFijo import EmpleadoFijo
from contratista import Contratista

def main():
    print("=" * 60)
    print("        SISTEMA DE GESTIÓN DE EMPLEADOS")
    print("=" * 60)

    
    emp = Empleado(1, 2000000, "Carlos López")
    print("\n[Empleado Base]")
    print(emp)
    
    emp.set_nombre("Carlos A. López")
    emp.set_salario(2100000)
    print("Después de actualizar nombre y salario:")
    print(emp)

    print("-" * 60)

    
    fijo = EmpleadoFijo(2, 0, "María García", 3500000)
    print("\n[Empleado Fijo]")
    print(fijo)
    
    fijo.set_salarioFijo(3800000)
    print("Después de actualizar salario fijo:")
    print(fijo)

    print("-" * 60)

    
    contratista = Contratista(3, 0, "Luis Martínez", 75000, 160)
    print("\n[Contratista]")
    print(contratista)
    
    contratista.set_tarifaHora(85000)
    contratista.set_horasTrabajadas(180)
    print("Después de actualizar tarifa y horas:")
    print(contratista)

    print("-" * 60)

    
    print("\n[Polimorfismo - calcularSalario()]")
    empleados = [emp, fijo, contratista]
    for e in empleados:
        print(f"  {e.get_nombre():<20} → Salario: ${e.calcularSalario():>12,.2f}")

    print("=" * 60)

if __name__ == "__main__":
    main()