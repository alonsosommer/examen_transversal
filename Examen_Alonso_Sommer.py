#menu y leer entero
def leer_opcion(opcion):
    opcion=leer_entero("Ingrese una opcion: ")
    if 0<opcion<=6:
        return opcion
    print("Debe seleccionar una opción válida")

def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Numero no valido.")

#opcion 1
def opcion1(juegos,inventario):
    plataforma=input("Ingrese plataforma a consultar: ").upper()
    stock_plataforma(plataforma,juegos,inventario)
    
def stock_plataforma(plataforma,juegos,inventario):
    total=0
    for codigo,datos in juegos.items():
        if plataforma==datos[1]:
            total+=inventario[codigo][1]
    if total==0:
        print("No se encuentran juegos de ",plataforma)
    else: print(total)

#opcion2
def opcion2(juegos,inventario):
    p_min=leer_entero("Ingrese precio mínimo:")
    p_max=leer_entero("Ingrese precio máximo:")
    if p_min>p_max: print("Ingrese un valor maximo superior al minimo")
    busqueda_precio(p_min, p_max,juegos,inventario)

def busqueda_precio(p_min, p_max,juegos,inventario):
    preciados=[]
    for codigo,dato in inventario.items():
        if p_min<=dato[0] and p_max>=dato[0]:
            preciados.append(juegos[codigo][0]+"--"+codigo)
    if preciados:
        preciados.sort()
        print(preciados)
    else: print("No hay juegos en tu rango de precios.")
    
#opcion3
def opcion3(juegos,inventario):
    repetir="s"
    while repetir=="s":
        codigo=input("Ingrese código del juego:").upper()
        nuevo_precio=leer_entero("Ingrese nuevo precio:")
        actualizar_precio(codigo, nuevo_precio,juegos,inventario)
        repetir=input("¿Desea actualizar otro precio (s/n)?")

def actualizar_precio(codigo, nuevo_precio,juegos,inventario):
    if buscar_codigo(codigo,juegos):
        inventario[codigo][0]=nuevo_precio
        print("Precio actualizado")
    else: print("El código no existe")

def buscar_codigo(codigo,juegos):
    for cod in juegos:
        if cod==codigo:
            return True
    return False

#opcion4
def opcion4(juegos,inventario):
    codigo=input("Ingrese el codigo: ").upper()
    titulo=input("Ingrese el titulo: ").lower().capitalize()
    plataforma=input("Ingrese la plataforma: ").upper()
    genero=input("Ingrese el genero: ").lower().capitalize()
    clasificacion=input("Ingrese la clasificacion (E/T/M): ").upper()
    multiplayer=input("¿Es multiplayer? (s/n): ").lower()
    editor=input("Ingrese el editor: ").lower().capitalize()
    precio=leer_entero("Ingrese el precio: ")
    stock=leer_entero("Ingrese el stock: ")

    errores=[
        (not validar_texto(codigo),"Error con el codigo."),
        (not validar_texto(titulo),"Error con el titulo."),
        (not validar_texto(plataforma),"Error con la plataforma."),
        (not validar_texto(genero),"Error con el genero."),
        (not validar_clasificacion(clasificacion),"Error con la clasificacion."),
        (not validar_multiplayer(multiplayer),"Error con multiplayer"),
        (not validar_texto(editor),"Error con el editor."),
        (not validar_precio(precio),"Error con el precio."),
        (not validar_stock(stock),"Error con el stock.")     
    ]

    for error,mensaje in errores:
        if error:
            print(mensaje)
        elif buscar_codigo(codigo,juegos):
            print("El código ya existe")
            break
        elif not error:
            print("Juego agregado")
            agregar_juego(juegos,inventario,codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock)
            
def validar_texto(texto):
    return texto!=""

def validar_clasificacion(clas):
    return clas in ("E","T","M")

def validar_multiplayer(multi):
    return multi in ("s","n")

def validar_precio(numero):
    return numero>0

def validar_stock(numero):
    return numero>=0

def agregar_juego(juegos,inventario,codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    juegos[codigo]=[titulo, plataforma, genero, clasificacion, multiplayer, editor]
    inventario[codigo]=[precio,stock]

#opcion5
def eliminar_juego(juegos,inventario):
    codigo=input("Ingrese código del juego:").upper()
    buscar_codigo(codigo,juegos)
    if buscar_codigo(codigo,juegos):
        del juegos[codigo]
        del inventario[codigo]
        print("Juego eliminado")
    elif not buscar_codigo(codigo,juegos):
        print("El código no existe")

def menu():
    juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'SWITCH', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'SWITCH', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'XBOX', 'estrategia', 'M', False, 'IronGate']
    }

    inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
    }

    opcion=0
    while opcion!=6:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Stock por plataforma")
        print("2. Búsqueda de juegos por rango de precio")
        print("3. Actualizar precio de juego")
        print("4. Agregar juego")
        print("5. Eliminar juego")
        print("Salir")
        print("=====================================")

        opcion=leer_opcion(opcion)
        match opcion:
            case 1:
                opcion1(juegos,inventario)
            case 2:
                opcion2(juegos,inventario)
            case 3:
                opcion3(juegos,inventario)
            case 4:
                opcion4(juegos,inventario)
            case 5:
                eliminar_juego(juegos,inventario)
            case 6:
                print("Programa finalizado.")
                break
menu()