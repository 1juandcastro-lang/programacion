"""datos de un estudiante """

nombre = input("Ingrese su nombre: ")

edad_valida = False

while not edad_valida:
      try:
            edad = int(input("Ingrese su edad:"))
            if edad >= 0:
                  edad_valida = True
            else: 
                  print("La edad no puede ser negativa.")
      except ValueError:
            print("Debe introducir un número entero.")

anio = (edad + 1)
nota1=float(input("Ingrese su nota: ").replace(",", "."))
nota2 =float(input("Ingrese su nota: ").replace(",", "."))
nota3 =float(input("Ingrese su nota: ").replace(",", "."))
media = (nota1 + nota2 + nota3) / 3
print("Hola, " + nombre, ". el año que viene tendras ", + anio,
      " años.","\n","Tu nota media es ", (round(media, 2) ), sep="")







