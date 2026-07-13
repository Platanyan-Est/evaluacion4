productos = []

# Validaciones
def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_precio(precio):
    return precio > 0

def validar_stock(stock):
    return stock >= 0

# Funcion del sistema
def agregar_productos(lista_productos):
    nombre = input("Ingrese nombre del producto: ")

    if not validar_nombre(nombre):
        print("Error: nombre inválido.")
        return
    
    try:
        precio = float(input("Ingrese precio: "))
    except ValueError:
        print("Error: el precio debe ser numérico")
        return
    
    if not validar_precio(precio):
        print("Error: el precio debe ser mayor que cero.")
        return
    
    try:
        stock = int(input("Ingrese stock: "))
    except ValueError:
        print("Error: el stock debe ser un número entero.")
        return

    if not validar_stock(stock):
        print("Error: el stock no puede ser negativo.")
        return
    
    producto = {
        "nombre": nombre,
        "precio": precio,
        "stock": stock,
        "disponible": False
    }

    lista_productos.append(producto)

    print("Producto agregado correctamente. ")

def buscar_producto(lista_productos, nombre_buscar):

    for posicion in range(len(lista_productos)):
        if lista_productos[posicion]["nombre"] == nombre_buscar:
            return posicion
    
    return -1

def eliminar_producto(lista_productos):

    nombre = input("Ingrese el nombre del producto a eliminar: ")

    posicion = buscar_producto(lista_productos, nombre)

    if posicion != -1:
        lista_productos.pop(posicion)
        print("Producto eliminado correctamente. ")
    else:
        print(f"El producto '{nombre}' no se encuentra registrado.")

def actualizar_disponibilidad(lista_productos):

    for producto in lista_productos:

        if producto["stock"] > 0:
            producto["disponible"] = True
        else:
            producto["disponible"] = False

    print("Disponibilidad actualizada correctamente")

def mostrar_productos(lista_productos):

    actualizar_disponibilidad(lista_productos)

    if len(lista_productos) == 0:
        print("No existen productos registrados.")
        return

    print("\n=== Lista de Productos ===")

    for producto in lista_productos:

        estado = "Disponible"

        if not producto["disponible"]:
            estado = "No disponible"

        print(f"\nNombre: {producto['nombre']}")
        print(f"\nPrecio: {producto['precio']}")
        print(f"\nStock: {producto['stock']}")
        print(f"\nEstado: {estado}")
        print("*" * 40)
# Menu

def mostrar_menu():
    print("\n==== Menú Principal ====")
    print("1. Agregar producto")
    print("2. Buscar producto")
    print("3. Eliminar producto")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar productos")
    print("6. Salir")
    print("====================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe ingresar una opción entre 1 y 6.")
        except ValueError:
            print("Debe ingresar un número válido.")

# Programa Principal
while True:

    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_productos(productos)

    elif opcion == 2:

        nombre = input("Ingrese nombre del producto a buscar: ")

        posicion = buscar_producto(productos, nombre)

        if posicion != -1:
            
            producto = productos[posicion]

            print("\nProducto encontrado")
            print(f"Posición: {posicion}")
            print(f"Nombre: {producto['nombre']}")
            print(f"Precio: ${producto['precio']}")
            print(f"Stock: {producto['stock']}")
        
        else:
            print("Producto no encontrado.")
    
    elif opcion == 3:
        eliminar_producto(productos)
    
    elif opcion == 4:
        actualizar_disponibilidad(productos)
    
    elif opcion == 5:
        mostrar_productos(productos)

    elif opcion == 6:
        print("Gracias por usar el sistema. \nVuelva pronto.")
        break