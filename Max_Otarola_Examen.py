def main():
    productos = {
        'M001': ['Alimento Premium', 'comida', 'DogPlus', 10.0, True, False],
        'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8.0, False, False],
        'M003': ['Snack Dental', 'snack', 'BiteJoy', 1.0, True, True],
        'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
        'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
        'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2.0, False, False]
    }

    stock = {
        'M001': [32990, 12],
        'M002': [9990, 0],
        'M003': [5490, 25],
        'M004': [7990, 5],
        'M005': [11990, 7],
        'M006': [24990, 3]
    }


    continuar = True
    while continuar:
        print("\n========== MENU PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de productos por rango de precio")
        print("3. Actualizar precio de producto")
        print("4. Agregar producto")
        print("5. Eliminar producto")
        print("6. Salir")
        print("=====================================")
        
        opcion = leer_opcion()

        if opcion == 1:
            cat = input("Ingrese categoria a consultar: ")
            unidades_categoria(productos, stock, cat)

        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio minimo: "))
                    p_max = int(input("Ingrese precio maximo: "))
                    
                    if p_min < 0 or p_max < 0 or p_min > p_max:
                        raise ValueError
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")
            
            busqueda_precio(productos, stock, p_min, p_max)

        elif opcion == 3:
            while True:
                cod = input("Ingrese codigo del producto: ")
                
                while True:
                    try:
                        n_precio = int(input("Ingrese nuevo precio: "))
                        if n_precio > 0:
                            break
                        print("El precio debe ser un número entero mayor que cero.")
                    except ValueError:
                        print("Debe ingresar un valor entero válido.")
                
                if actualizar_precio(stock, cod, n_precio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                
                resp = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                while resp not in ("s", "n"):
                    resp = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                
                if resp == 'n':
                    break

        elif opcion == 4:
            cod = input("Ingrese código del producto: ")
            nom = input("Ingrese nombre: ")
            cat = input("Ingrese categoría: ")
            mar = input("Ingrese marca: ")
            
            peso_str = input("Ingrese peso (kg): ")
            imp_str = input("¿Es importado? (s/n): ").lower()
            cach_str = input("¿Es para cachorro? (s/n): ").lower()
            prec_str = input("Ingrese precio: ")
            unid_str = input("Ingrese unidades: ")

            v_valido = True
            
            if not validar_codigo(productos, cod):
                print("Error: El código no debe estar vacío ni existir previamente.")
                v_valido = False
            elif not validar_nombre(nom):
                print("Error: El nombre no puede estar vacío.")
                v_valido = False
            elif not validar_categoria(cat):
                print("Error: La categoría no puede estar vacía.")
                v_valido = False
            elif not validar_marca(mar):
                print("Error: La marca no puede estar vacía.")
                v_valido = False
            elif not validar_peso(peso_str):
                print("Error: El peso debe ser un número decimal mayor que cero.")
                v_valido = False
            elif not validar_importado(imp_str):
                print("Error: Para importado debe ingresar 's' o 'n'.")
                v_valido = False
            elif not validar_cachorro(cach_str):
                print("Error: Para cachorro debe ingresar 's' o 'n'.")
                v_valido = False
            elif not validar_precio(prec_str):
                print("Error: El precio debe ser un entero mayor que cero.")
                v_valido = False
            elif not validar_unidades(unid_str):
                print("Error: Las unidades deben ser un entero mayor o igual a cero.")
                v_valido = False

            if v_valido:
                peso_kg = float(peso_str)
                es_importado = True if imp_str == 's' else False
                es_para_cachorro = True if cach_str == 's' else False
                precio = int(prec_str)
                unidades = int(unid_str)
                
                if agregar_producto(productos, stock, cod, nom, cat, mar, peso_kg, es_importado, es_para_cachorro, precio, unidades):
                    print("Producto agregado")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            cod = input("Ingrese código del producto que desea eliminar: ")
            if eliminar_producto(productos, stock, cod):
                print("Producto eliminado")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            continuar = False

def leer_opcion():
    """Solicita la opción del menú, la valida y maneja excepciones."""
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def unidades_categoria(dict_productos, dict_stock, categoria):
    """Busca y acumula las unidades disponibles de una categoría sin distinguir mayúsculas."""
    total_unidades = 0
    categoria_buscar = categoria.lower()
    
    for codigo, datos in dict_productos.items():
        if datos[1].lower() == categoria_buscar:
            if codigo in dict_stock:
                total_unidades += dict_stock[codigo][1]
                
    print(f"El total de unidades disponibles es: {total_unidades}")


def busqueda_precio(dict_productos, dict_stock, p_min, p_max):
    """Muestra productos en un rango de precios y con stock, ordenados alfabéticamente."""
    resultados = []
    for codigo, datos_stock in dict_stock.items():
        precio = datos_stock[0]
        unidades = datos_stock[1]
        
        if p_min <= precio <= p_max and unidades > 0:
            if codigo in dict_productos:
                nombre_prod = dict_productos[codigo][0]
                resultados.append(f"{nombre_prod}--{codigo}")
                
    if resultados:
        resultados.sort()
        print(f"Los productos encontrados son: {resultados}")
    else:
        print("No hay productos en ese rango de precios.")


def buscar_codigo(dict_stock, codigo):
    """Verifica si un código existe recorriendo el diccionario explícitamente con un ciclo for."""
    for cod in dict_stock:
        if cod.upper() == codigo.upper():
            return True
    return False


def actualizar_precio(dict_stock, codigo, nuevo_precio):
    """Actualiza el precio de un producto utilizando buscar_codigo."""
    if buscar_codigo(dict_stock, codigo):
        for cod in dict_stock:
            if cod.upper() == codigo.upper():
                dict_stock[cod][0] = nuevo_precio
                return True
    return False


def eliminar_producto(dict_productos, dict_stock, codigo):
    if buscar_codigo(dict_stock, codigo):
        clave_exacta = None
        for cod in dict_stock:
            if cod.upper() == codigo.upper():
                clave_exacta = cod
                break
        
        if clave_exacta:
            del dict_productos[clave_exacta]
            del dict_stock[clave_exacta]
            return True
    return False


def agregar_producto(dict_productos, dict_stock, codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
    """Inserta el nuevo producto en ambas estructuras de datos si el código no se duplica."""
    if buscar_codigo(dict_stock, codigo):
        return False
        
    codigo_up = codigo.upper()
    dict_productos[codigo_up] = [nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro]
    dict_stock[codigo_up] = [precio, unidades]
    return True


def validar_codigo(dict_productos, codigo):
    """Valida que el código no esté vacío y reutiliza buscar_codigo para evitar duplicados."""
    if not codigo or codigo.strip() == "":
        return False
    
    if buscar_codigo(dict_productos, codigo):
        return False
    return True


def validar_nombre(nombre):
    if not nombre or nombre.strip() == "":
        return False
    return True


def validar_categoria(categoria):
    if not categoria or categoria.strip() == "":
        return False
    return True


def validar_marca(marca):
    if not marca or marca.strip() == "":
        return False
    return True


def validar_peso(peso_str):
    try:
        peso = float(peso_str)
        return peso > 0
    except ValueError:
        return False


def validar_importado(importado_str):
    return importado_str in ['s', 'n']


def validar_cachorro(cachorro_str):
    return cachorro_str in ['s', 'n']


def validar_precio(precio_str):
    try:
        precio = int(precio_str)
        return precio > 0
    except ValueError:
        return False


def validar_unidades(unidades_str):
    try:
        unidades = int(unidades_str)
        return unidades >= 0
    except ValueError:
        return False


# Ejecución del programa
if __name__ == "__main__":
    main()