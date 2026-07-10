def leer_opcion():
    while True:
        print("========== MENU PRINCIPAL ==========")
        print("1. Stock total por categoria")
        print("2. Busqueda de productos por rango de precio")
        print("3. Actualizar cantidad en stock")
        print("4. Agregar producto")
        print("5. Eliminar producto")
        print("6. Salir")
        print("=====================================")

        try:
            opcion = int(input("ingrese una opcion: "))
            if opcion <=0 or opcion >6:
                print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")
    
def stock_categoria(categoria, diccionario_productos, diccionario_stock):

    categoria = categoria.strip().lower()
    cantidad_categorias = 0

    for codigo_producto, producto in diccionario_productos.items():
        if categoria == producto[1]:

            for codigo_stock, stock in diccionario_stock.items():
                if codigo_producto == codigo_stock:
                    cantidad_categorias += stock[1]
                    break
    print(f"El total de unidades disponibles es de {cantidad_categorias}")
def busqueda_precio(p_min, p_max, diccionario_productos, diccionario_stock):
    lista_busqueda = []

    for codigo_producto 




def buscar_codigo(codigo):
    pass


















productos = {
    'PET1': ['Croquetas Adulto', 'alimento', 'perro', 'L', False, 'DogChow'],
    'PET2': ['Pelota de goma', 'juguete', 'perro', 'M', False, 'PlayPet'],
    'PET3': ['Antiparasitario', 'medicamento', 'gato', 'S', True, 'VetPlus'],
    'PET4': ['Arena sanitaria', 'accesorio', 'gato', 'L', False, 'CleanCat'],
    'PET5': ['Alimento cachorro', 'alimento', 'perro', 'M', False, 'DogChow'],
    'PET6': ['Jaula transportadora', 'accesorio', 'ave', 'M', False, 'FlyCage'],
}

stock = {
    'PET1': [12990, 15],
    'PET2': [4990, 20],
    'PET3': [8990, 0],
    'PET4': [6990, 10],
    'PET5': [11990, 8],
    'PET6': [24990, 3],
}

while True:
    opcion = leer_opcion()
    
    match opcion:
        case 1:
            tipo_buscar = input("ingrese categoria a consultar: ")

            stock_categoria(tipo_buscar, productos, stock)
        case 2:
            try:
                rango_minimo = int(input("ingrese precio minimo: "))
                rango_maximo =int(input("ingrese precio maximo: "))
            
            except ValueError:
                print("Debe ingresar valores enteros") 

