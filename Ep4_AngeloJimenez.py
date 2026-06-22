# Lista
estudiante = []

# Validacion
def validar_estudiante(lista_principal):
    while True:
        try:
            nombre = input("Ingrese nombre del estudiante: ")
            if " " not in nombre.strip():
                return(nombre)
            else:
                print("Nombre invalido")
        except ValueError:
            print("Nombre invalido")

def validar_edad(lista_principal):
    while True:
        try:
            edad = int(input("Ingrese la edad del estudiante: "))
            if edad > 0:
                return(edad)
            else:
                print("Edad tiene que ser un numero mayor que 0")
        except ValueError:
            print("Edad tiene que ser un numero entero")
    
def validar_nota(lista_principal):
    while True:
        try:
            nota = float(input("Ingrese la nota del estudiante: "))
            if nota >= 1.0 and nota <= 7.0:
                return(nota)
            else:
                print("Nota tiene que estar entre 1.0 y 7.0")
        except:
            print("Nota tiene que ser un numero")

def validar_opcion():
    while True:
        try:
            opcion = int(input("Ingrese la opción: "))
            if opcion >= 1 and opcion <= 6:
                return(opcion)
            else:
                print("Opción no dentro del rango")
                return
        except ValueError:
            print("Opcion tiene que ser numerica")
            return
# Menu

def menu_principal():
    print("====Menú Principal===")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================")
    


# Funciones del sistema

def agregar_estudiante(lista_principal):

    estudiante = {
        "nombre" == nombre,
        "edad" == edad,
        "nota" == nota
    }

    lista_principal.append(estudiante)

def buscar_estudiante(lista_principal):
    
 
# Programa principal

while True:

    menu_principal()
    opcion = validar_opcion()

    if opcion == 1:

        nombre = validar_estudiante(estudiante)
        edad = validar_edad(estudiante)
        nota = validar_nota(estudiante)

        agregar_estudiante(estudiante)

    if opcion == 2:
        buscar_estudiante(estudiante)
        
    elif opcion == 6:
        break