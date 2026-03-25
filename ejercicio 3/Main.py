from Estudiante import Estudiante
from Curso import Curso

# Crear 4 estudiantes
est1 = Estudiante("Ana García",    "EST-001", "Ingeniería de Sistemas")
est2 = Estudiante("Carlos López",  "EST-002", "Administración")
est3 = Estudiante("Rosa García",  "EST-003", "Ingeniería de Sistemas")
est4 = Estudiante("Juan Pérez",    "EST-004", "Contaduría")

# Crear 4 cursos
cur1 = Curso("Programación I",   "CUR-101", 3)
cur2 = Curso("Matemáticas",      "CUR-102", 4)
cur3 = Curso("Base de Datos",    "CUR-103", 3)
cur4 = Curso("Contabilidad",     "CUR-104", 2)

# Matricular estudiantes en cursos
est1.matricular_curso(cur1)
est1.matricular_curso(cur2)
est1.matricular_curso(cur3)

est2.matricular_curso(cur2)
est2.matricular_curso(cur4)

est3.matricular_curso(cur1)
est3.matricular_curso(cur3)

est4.matricular_curso(cur2)
est4.matricular_curso(cur4)

# Mostrar cursos por estudiante
print("=== Cursos por estudiante ===")
for est in [est1, est2, est3, est4]:
    print(f"\n{est}")
    for curso in est.cursos:
        print(f"   • {curso}")

# Mostrar estudiantes por curso
print("\n=== Estudiantes por curso ===")
for cur in [cur1, cur2, cur3, cur4]:
    print(f"\n{cur}")
    for est in cur.estudiantes:
        print(f"   • {est}")