#Funciones de Validacion
def validar_codigo_vacio(codigo):
    return codigo.strip()!= ""

def validar_nombre(nombre):
    return nombre.strip()!= ""

def validar_categoria(categoria):
    return categoria.strip()!= ""

def validar_marca(marca):
    return marca.strip()!= ""

def validar_peso_kg(peso_kg):
    try:
        peso = float(peso_kg)
        return peso > 0
    except ValueError:
        return False
    
def validar_es_importado(es_importado):
    return es_importado in ['s','n']

def validar_es_para_cachorro(es_cachorro):
    return es_cachorro in ['s','n']

def validar_precio(precio):
    try:
        valor = int(precio)
        return valor > 0
    except ValueError:
        return False

def validar_unidades (unidades):
    try:
        valor = int(unidades)
        return valor >= 0
    except ValueError:
        return False
    
#Funciones Lógicas del sistema
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida.")
        except ValueError:
            print("Debe seleccionar una opción válida.")

def buscar_codigo (codigo, diccionario):
    for clave in diccionario.keys():
        if clave.upper == codigo.upper():
            return True
    return False

def unidades_categoria(categoria, productos, stock):
    total_unidades = 0
    for cod, datos in productos.items():
        if datos[1].lower()== categoria.lower():
            total_unidades += stock[cod][1]
    print(f"El total de unidades disponibles es: {total_unidades}")

def busqueda_precio(p_min, p_max, productos, stock):
    resultados = []
    for codigo, datos_stock in stock.items():
        precio = datos_stock[0]
        unidades = datos_stock[1]
        if p_min <= precio <= p_max and unidades > 0:
            nombre = productos[cod][0]
    resultados.append(f"{nombre}--{cod}")

    if len(resultados)> 0:
        resultados.sort()
        print(f"Los productos encontrados son: {resultados}")
    else:
        print("No hay productos en ese rango de precio.")

def actualizar_precio(codigo, nuevo_precio, stock):
    if buscar_codigo(codigo, stock):
        codigo_upper = codigo.upper()
        stock[codigo_upper][0] = nuevo_precio
        return True
    return False

def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_cachorro,precio,unidades, stock, productos):
    if buscar_codigo(codigo, stock, productos):
        return False
    codigo_upper = codigo.upper()
    es_importado_bool= True if es_importado.lower() == 's' else False
    es_cachorro_bool= True if es_cachorro.lower() == 's' else False
    
    productos[codigo_upper] = [nombre,categoria,marca,peso_kg,es_importado,es_cachorro]
    stock[codigo_upper] = [int(precio), int[unidades]]

def eliminar_producto(codigo, productos, stock):
    if buscar_codigo (codigo, productos, stock):
        codigo_upper = codigo.upper()
        del productos[codigo_upper]
        del stock[codigo_upper]
        return True
    return False

#Programa Main
productos = {
    'M001': ['Alimento premium', 'comida', 'DogPlus', 10 , True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPets', 2, False, False]
}

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3]
}

while True: 
    print("\n==========MENÚ PRINCIPAL==========")
    print("1. Unidades por categoria.")
    print("2. Busqueda de productos por rango de precio.")
    print("3. Actualizar precio de producto.")
    print("4. Agregar producto.")
    print("5. Eliminar producto.")
    print("6. Salir.")
    print("====================================")

    opcion = leer_opcion()

    if opcion == 1:
        categoria_buscada = input("Ingrese categoría a consultar: ")
        unidades_categoria(categoria_buscada, productos, stock)
    elif opcion == 2:
        while True:
            try:
                p_min= int(input("Ingrese precio mínimo: "))
                p_max= int(input("Ingrese precio máximo: "))
                if p_min >= 0 and p_max >=0 and p_min <= p_max:
                    busqueda_precio(p_min, p_max, productos, stock)
                    break
                else:
                    print("Error: Los precios deben ser positivos y el mínimo menor o igual al máximo.")
            except ValueError:
                print("Debe ingresar valores enteros.")
    elif opcion == 3:
        while True: 
            cod = input("Ingrese código del producto: ")
            precio_str = input("Ingrese nuevo precio: ")

            if validar_precio(precio_str):
                nuevo_precio = int(precio_str)
                if actualizar_precio(cod, nuevo_precio,stock):
                    print("Precio actualizado.")
                else:
                    print("El código no existe.")
            else:
                print("Error: El precio debe ser un número entero positivo.")
            resp = input("¿Desea actualizar otro precio? (s/n): ").lower()
            if resp != 's':
                break
    elif opcion == 4:
        cod = input("Ingrese código del producto: ")
        nombre = input("Ingrese nombre del producto: ")
        categoria = input("Ingrese categoría del producto: ")
        marca = input("Ingrese marca del producto: ")
        peso_kg = input("Ingrese peso del producto: ")
        es_importado = input("El producto es importado? (s/n): ")
        es_cachorro = input("El producto es para cachorro? (s/n): ")
        prec = input("Ingrese el precio: ")
        stk = input("Ingrese cantidad de Stock: ")

        if not validar_codigo_vacio(cod):
            print("Error: El código no puede estar vacío, ni ser igual a un código ya creado.")
        elif not validar_nombre(nombre):
            print("Error: El nombre no puede estar vacío ni contener sólo espacios en blanco.")
        elif not validar_categoria(categoria):
            print("Error: La categoría no puede estar vacía ni contener sólo espacios en blanco.")
        elif not validar_marca(marca):
            print("Error: La marca no puede estar vacía ni contener sólo espacios en blanco. ")
        elif not validar_peso_kg(peso_kg):
            print("Error: El número debe ser mayor a cero.")
        elif not validar_es_importado(es_importado):
            print("Error: Los datos ingresados deben ser 's' o 'n'. ")
        elif not validar_es_para_cachorro(es_cachorro):
            print("Error: Los datos ingresados deben ser 's' o 'n'. ")
        elif not validar_precio(prec):
            print("Error: El número debe ser mayor a cero.")
        elif not validar_unidades(stk):
            print("Error: El número debe ser mayor o igual a cero.")
        else:
            if agregar_producto(cod,nombre,categoria,marca,peso_kg,es_importado,es_cachorro,prec,stk):
                print("Producto agregado correctamente.")
            else:
                print("El código ya existe.")
    elif opcion == 5: 
        cod = input("Ingrese código del producto que desea eliminar: ")
        if eliminar_producto(cod):
            print("Producto eliminado.")
        else: 
            print("El código no existe.")
    elif opcion == 6:
        print("Programa finalizado.")
        break
    else:
        print("Debe seleccionar una opción válida.")

        
    

