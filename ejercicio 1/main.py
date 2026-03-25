from estudiante import Estudiante
from profesor import Profesor 
from libro import Libro 


estudiante1 = Estudiante("12345", "Juan", "Pérez", "juan@ejemplo.com", "Ingeniería Informática")
estudiante2 = Estudiante("67890", "María", "Gómez", "maria@ejemplo.com", "Ciencias Sociales")
estudiante3 = Estudiante("54321", "Carlos", "López", "carlos@ejemplo.com", "Arquitectura")
estudiante4 = Estudiante("33128", "Vanesa", "Giraldo", "vanesa@ejemplo.com", "Adm empresas")
estudiante5 = Estudiante("89812", "Estiven", "Bohorquez", "estiven@ejemplo.com", "ingenieria Informatica")
estudiante6 = Estudiante("11029", "Claudia", "Jaramillo", "claudia@ejemplo.com", "psicologia")

profesor1 = Profesor("11111", "Dr. Smith", "Johnson", "smith@ejemplo.com", "Departamento de Física")
profesor2 = Profesor("22222", "Dr. Brown", "Davis", "brown@ejemplo.com", "Departamento de Química")
profesor3 = Profesor("33333", "Dr. Wilson", "Miller", "wilson@ejemplo.com", "Departamento de Biología")
profesor4 = Profesor("44444", "Dr. Nelson", "Sepulveda", "nelson@ejemplo.com", "Departamento de Matematicas")

print(estudiante1.prestar_libro("Cien años de soledad"))
print(estudiante1.prestar_libro("Don Quijote de la Mancha"))
print(estudiante1.prestar_libro("El amor en los tiempos del cólera"))
print(estudiante1.prestar_libro("La sombra del viento"))