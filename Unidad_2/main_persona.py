from estudiante import Estudiante
from docente import Docente

estudiante1 = Estudiante("Jose", "Sigcha", "0107332355", "0985067232", "jsigcha@instituto.edu.ec", 21, "Tarqui", "Software", [1, 2, 3, 4, 5])
print(estudiante1.validar_edad())

estudiante2 = Estudiante("María", "Quito", "0106482910", "0991234567", "mquito@instituto.edu.ec", 20, "El Vecino", "Software", [4, 5, 4, 5, 4])
print(estudiante2.validar_edad())

estudiante3 = Estudiante("Carlos", "Lema", "0105918273", "0987654321", "clema@instituto.edu.ec", 22, "Yanuncay", "Electronica", [3, 4, 4, 3, 5])
print(estudiante3.validar_edad())

estudiante4 = Estudiante("Valeria", "Peralta", "0108123456", "0963456789", "vperalta@instituto.edu.ec", 19, "Totoracocha", "Contabilidad", [5, 5, 4, 5, 5])
print(estudiante4.validar_edad())

estudiante5 = Estudiante("Diego", "Chávez", "0104758392", "0978901234", "dchavez@instituto.edu.ec", 23, "Baños", "Arquitectura", [2, 3, 4, 3, 4])
print(estudiante5.validar_edad())





docente1 = Docente("Andrés", "Molina", "0105123489", "0998112233", "amolina@instituto.edu.ec", 38, "El Batán", "Programación", 20, 0)
print(docente1.calcular_salario())

docente2 = Docente("Patricia", "Cordero", "0104892311", "0987223344", "pcordero@instituto.edu.ec", 44, "Cañaribamba", "Base de Datos", 15, 0)
print(docente2.calcular_salario())

docente3 = Docente("Fernando", "Astudillo", "0103984756", "0965334455", "fastudillo@instituto.edu.ec", 51, "Sucre", "Redes", 18, 0)
print(docente3.calcular_salario())

docente4 = Docente("Sofía", "Vintimilla", "0106754321", "0979445566", "svintimilla@instituto.edu.ec", 34, "San Sebastián", "Matemática", 25, 0)
print(docente4.calcular_salario())

docente5 = Docente("Marcelo", "Tobar", "0102876543", "0994556677", "mtobar@instituto.edu.ec", 47, "Hermano Miguel", "Ingeniería de Software", 12, 0)
print(docente5.calcular_salario())