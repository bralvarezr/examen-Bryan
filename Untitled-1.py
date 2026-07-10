def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Intenta ingresar la opcion: "))
            if opcion > 0 and opcion <= 6:
                return opcion
            else:
                print("El numero ingresado es menor a 0, o es mayor que 6")
        except Exception:
            print("El dato ingresado no es valido porfaor ingrese una opcion valida")

def stockPorPlataforma(busquedaPorPlataforma,diccionarioJuegos, diccionarioInventario):
    acumuladorInvntario = 0
    for codigoJuegos, elemento in diccionarioJuegos.items():
        if busquedaPorPlataforma == elemento[1]:
            for codigoInventario, stock in diccionarioInventario.items():
                if codigoJuegos == codigoInventario:
                    acumuladorInvntario += stock[1]
    print(f"La busqueda de la plataforma {busquedaPlataforma} su cantidad disponible es de: {acumuladorInvntario}")

def busquedaPrecio(p_min,p_max,diccionarioJuegos, diccionarioInventario):
    if p_min <= p_max:
        for codigoInventario, precio in diccionarioInventario.items():
            if p_min <= precio[0] and p_max.len() >= precio [0]:
                if precio[1] != 0: 
                    for codigoJuego, elemento in diccionarioJuegos.items():
                        if codigoJuego == codigoInventario:
                            print (f"Titulo {elemento[0]}---Codigo{codigoJuego}") 
                else:
                    print("No se encuentra el stock")
    else:
        print("Ingrese un valor mayor que el minimo")

def validacionCodigo(codigo):
    if codigo.strip() == "":
        return False
    else:
        return True

def validacionTitulo(titulo):
    if titulo.strip() == "":
        return False
    else:
        return True

def validacionPlataforma(plataforma):
    if plataforma.strip() == "":
        return False
    else:
        return True

def validacionGenero(genero):
    if genero.strip() == "":
        return False
    else:
        return True

def validacionClasificacion(clasificacion):
    if clasificacion.upper() == "E" or clasificacion.upper() == "T" or clasificacion.upper() == "M":
        return True
    else:
        return False

def validacionmultiplayer(multiplayer):
    if multiplayer.lower() == "s":
        return True
    else:
        return False
def validacionEditor(editor):
    if editor.trip() =="":
        return False
    else:
        return True

def validacionPrecio(precio):
    if precio > 0:
        return True
    else:
        return False

def validacionStock(stock):
    if stock >= 0:
        return True
    else:
        return False

def agregarJuego(codigo,titulo,plataforma,genero,clasificacion,multiplayer,editor,precio,stock,diccionarioJuegos,diccionarioInventario):
    diccionarioJuegos.append() = {codigo,
                                  [titulo,
                                  plataforma,
                                  genero,
                                  clasificacion,
                                  multiplayer,
                                  editor],
                                  } 
    diccionarioInventario.append() = {codigo,
                                      [precio.int(),
                                       stock.int()],
                                       }
    
#Menu principal

juegos = {
'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True,'NovaStudio'],
'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False,'BrightWorks'],
'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True,'OrionGames'],
'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True,'VelocityLab'],
'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False,'GreenSeed'],
'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False,'IronGate'],
}

inventario = {
'G001': [9990, 7],
'G002': [19990, 0],
'G003': [42990, 3],
'G004': [14990, 5],
'G005': [17990, 9],
'G006': [39990, 2],
}

while True:
    mostrarMenu()
    opcionSeleccionada = leer_opcion()
    if opcionSeleccionada == 1:
        busquedaPlataforma = input("Ingrese el nombre de la plataforma").upper()
        stockPorPlataforma(busquedaPlataforma, juegos, inventario)
    elif opcionSeleccionada == 2:
        while True:
            try:
                precio_minimo = int(input("Ingresa el precio minimo del videojuego: "))
                if precio_minimo > 0:
                    break
                else:
                    print("Debe ingresar valores enteros")
            except Exception:
                print("Debe ingresar valores enteros")
        while True:
            try:
                precio_maximo = int(input("Ingresa el prcio maximo del videojuego: "))
                if precio_maximo > 0:
                    break
                else:
                    print("Debe ingresar valores enteros")
            except Exception:
                print("Debe ingresar valores enteros")
        busquedaPrecio(precio_minimo,precio_maximo,juegos,inventario)
    elif opcionSeleccionada == 4:
        codigo = input("Ingrese el codigo el videojuego: ")
        titulo = input("ingrese el titulo del viedojuego: ")
        plataforma = input("Ingrese la plataforma: ")
        genero = input("Ingrese el genero: ")
        clasificacion = input("Ingrese la clasificacion: ")
        multiplayer = input("¿Su juego es multiplayer S/N?: ")
        editor = input("Ingrese editor:")
        precio = int(input("Ingrese el precio:"))
        stock = int(input("Ingrese el stock: "))


        validadoCodigo = validacionCodigo(codigo)
        validadoTitulo = validacionTitulo(titulo)
        validadoPlataforma = validacionPlataforma(plataforma)
        validadoGenero = validacionGenero(genero)
        validadoClasificacion = validacionClasificacion(clasificacion)
        validadoMultiplayer = validacionmultiplayer(multiplayer)
        validadoEditor = validacionEditor(editor)
        validadoPrecio = validacionPrecio(precio)
        validadoStock = validacionStock(stock)

        if validadoCodigo == True and validadoTitulo == True and validadoPlataforma == True and validadoGenero == True and validadoClasificacion == True and validadoMultiplayer == True and validadoMultiplayer == True and validadoEditor == True and validadoPrecio == True and validadoStock == True:
            agregarJuego(codigo,titulo,plataforma,genero,clasificacion,multiplayer,editor,precio,stock,juegos,inventario)
            print("Juego agregado")
        else:
            print("Datos no validos")
    elif opcionSeleccionada == 6:
        print("Programa finalizado.")
        break


