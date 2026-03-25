# 📚 Proyecto de Programación Orientada a Objetos (POO)

Colección de 10 ejercicios prácticos para aprender y aplicar los conceptos fundamentales de Programación Orientada a Objetos en Python.

## 🎯 Objetivo del Proyecto

Este proyecto está diseñado como material educativo para comprender y practicar los pilares de la POO:
- **Herencia**
- **Encapsulamiento**
- **Polimorfismo**
- **Abstracción**
- **Composición**
- **Asociación**

## 📁 Estructura del Proyecto

```
POO Brahian/
├── ejercicio 1/          # Sistema de Biblioteca (Herencia)
├── ejercicio 2/          # Cuenta Bancaria (Encapsulamiento)
├── ejercicio 3/          # Automóvil (Composición)
├── ejercicio 4/          # Equipo Deportivo (Asociación)
├── ejercicio 5/          # Formas Geométricas (Herencia + Polimorfismo)
├── ejercicio 6/          # Empleados (Herencia + Polimorfismo)
├── ejercicio 7/          # Vehículos (Herencia Abstracta)
├── ejercicio 8/          # Sistema de Pedidos (Asociación Múltiple)
├── ejercicio 9/          # Zoológico (Sistema Complejo)
├── ejercicio 10/         # Zoológico Mejorado (Encapsulamiento Avanzado)
└── README.md
```

## 📋 Descripción de Ejercicios

### 🏛️ Ejercicio 1: Sistema de Biblioteca
**Concepto:** Herencia Simple
- Clase base: `Usuario`
- Clases derivadas: `Estudiante`, `Profesor`
- Funcionalidad: Préstamo de libros con límites diferenciados

### 💰 Ejercicio 2: Cuenta Bancaria
**Concepto:** Encapsulamiento
- Atributos privados con getters/setters
- Validación de operaciones (depósitos/retiros)
- Control de acceso a datos sensibles

### 🚗 Ejercicio 3: Automóvil y Motor
**Concepto:** Composición
- Relación "tiene-un": Automóvil → Motor
- Objetos anidados y dependencia
- Ciclo de vida compartido

### ⚽ Ejercicio 4: Equipo Deportivo
**Concepto:** Asociación
- Relación bidireccional: Equipo ↔ Jugador
- Gestión de colecciones
- Ciclos de vida independientes

### 📐 Ejercicio 5: Formas Geométricas
**Concepto:** Herencia + Polimorfismo
- Clase abstracta: `FormaGeometrica`
- Clases concretas: `Círculo`, `Rectángulo`
- Métodos polimórficos

### 👥 Ejercicio 6: Sistema de Empleados
**Concepto:** Herencia + Polimorfismo
- Clase base: `Empleado`
- Clases derivadas: `EmpleadoFijo`, `Contratista`
- Cálculo de salarios polimórfico

### 🚢 Ejercicio 7: Vehículos
**Concepto:** Herencia Abstracta
- Clase base abstracta: `Vehiculo`
- Clases concretas: `Terrestres`, `Barcos`
- Métodos abstractos y específicos

### 🛒 Ejercicio 8: Sistema de Pedidos
**Concepto:** Asociación Múltiple
- Relaciones: Cliente ↔ Pedido ↔ Producto
- Gestión de inventario y facturación
- Composición y agregación

### 🦁 Ejercicio 9: Zoológico
**Concepto:** Sistema Complejo
- Múltiples relaciones y herencias
- Clases: `Animal`, `Mamifero`, `Aves`, `Cuidador`, `Jaula`
- Polimorfismo avanzado

### 🐾 Ejercicio 10: Zoológico Mejorado
**Concepto:** Encapsulamiento Avanzado
- Versión mejorada del sistema de zoológico
- Atributos privados con getters/setters en la clase base
- Mayor control de acceso y validación de datos
- Mismo sistema complejo con mejor encapsulamiento

## 🔧 Requisitos

- Python 3.7+
- No se requieren librerías externas
- Entorno virtual recomendado

## 🚀 Ejecución

Cada ejercicio es independiente y se ejecuta desde su directorio:

```bash
# Ejecutar un ejercicio específico
cd "ejercicio 1"
python main.py

# O ejecutar todos los ejercicios en secuencia
for dir in ejercicio*/
do
    echo "=== $dir ==="
    cd "$dir"
    python main.py
    cd ..
    echo ""
done
```

## 📊 Conceptos POO Implementados

| Ejercicio | Herencia | Encapsulamiento | Polimorfismo | Composición | Asociación |
|-----------|----------|-----------------|--------------|------------|------------|
| 1         | ✅        | ✅              | ❌           | ❌         | ❌         |
| 2         | ❌        | ✅              | ❌           | ❌         | ❌         |
| 3         | ❌        | ✅              | ❌           | ✅         | ❌         |
| 4         | ❌        | ✅              | ❌           | ❌         | ✅         |
| 5         | ✅        | ✅              | ✅           | ❌         | ❌         |
| 6         | ✅        | ✅              | ✅           | ❌         | ❌         |
| 7         | ✅        | ✅              | ✅           | ❌         | ❌         |
| 8         | ❌        | ✅              | ❌           | ✅         | ✅         |
| 9         | ✅        | ✅              | ✅           | ✅         | ✅         |
| 10        | ✅        | ✅              | ✅           | ✅         | ✅         |

## 📚 Material de Aprendizaje

Este proyecto es ideal para:
- Estudiantes de programación
- Cursos de POO
- Autoaprendizaje de Python
- Preparación de entrevistas técnicas

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Sugerencias:
- Nuevos ejercicios
- Mejoras en el código existente
- Documentación adicional
- Casos de prueba

## 📄 Licencia

Este proyecto tiene fines educativos. Siéntete libre de usarlo y modificarlo para tu aprendizaje.

---

**Autor:** Brahian  
**Propósito:** Material educativo para aprendizaje de POO  
**Última actualización:** Marzo 2026
