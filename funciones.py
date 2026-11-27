import random

def ingresar_datos(mensajes: list) -> list:
    """
    Pide por consola un dato por cada mensaje y retorna la lista de datos ingresados.
    
    Argumentos: 
                mensajes (list): mensajes que se muestran al pedir cada dato
    Retorna:
            list: datos ingresados por el usuario
    """
    lista = []
    for i in range(len(mensajes)):
        lista.append(input(mensajes[i]))
    return lista

def cargar_diccionario(claves:list, valores:list)-> dict:
    """ 
    Carga un diccionario con las claves y valores indicados
    
    
    Argumentos: 
                Claves: list
                Valores: list
    Retorna:
            dict: diccionario con las claves y valores.
    
    """
    diccionario = {}
    for i in range(len(claves)):
        diccionario.update({claves[i]:valores[i]})
        
    return diccionario

def normalizar_texto(dato:str)-> str:
    """ 
    Normaliza el dato pasandolo a mayusculas con el metodo .upper()

    Argumentos:
                dato (str): dato a normalizar en mayusculas
    Retorno:
            str: texto en mayusculas. 
 
    """
    dato = dato.upper()

    return dato

def generar_grupo(cantidad:int) -> str: #generamos los grupos de numeros aleatorios.
    """
    Genera un string con la cantidad de dígitos aleatorios indicada.

    Argumentos:
                
                cantidad (int): cantidad de dígitos a generar
    
    Retorno:
            
            str: dígitos generados
            
    
    """
    grupo = ""

    for i in range(cantidad):
        digito = random.randint(0, 9)
        grupo = grupo + str(digito)

    return grupo

def generar_isbn()->str:
    """
    Genera un ISBN de forma aleatoria, uniendo grupos y separandolos con -,
    utilizando el metodo .join()

    Argumentos:
                no recibe
    Retorna:
            str: ISBN generado de manera aleatoria
    
    
    """

    grupos = [generar_grupo(3), generar_grupo(1), generar_grupo(2), generar_grupo(6), generar_grupo(1)]

    isbn = "-".join(grupos)

    return isbn

def guardar_libros_csv(ruta: str, lista: list) -> None:

    """
    Reescribe el archivo CSV con todos los elementos de la lista.

    Argumentos:
                ruta (str): ruta del archivo CSV
                lista (list): lista de libros
    Retorno:
            None

    """

    archivo = open(ruta, "w") # APERTURA


    archivo.write("isbn,titulo,autor,genero,anio,stock,cantidad_prestamos\n") #fila de encabezados

    for i in range(len(lista)):

        libro = lista[i]
                                                                                                            # MANIPULACION
        #la línea de texto con los datos del libro, 
        linea = (libro["isbn"] + "," + libro["titulo"] + "," + libro["autor"] + "," +
                libro["genero"] + "," + str(libro["anio"]) + "," + str(libro["stock"]) + "," +
                str(libro["cantidad_prestamos"]) + "\n")
        
        archivo.write(linea)


    archivo.close()  #CIERRE

def cargar_libros_desde_csv(ruta: str)->list:
    """
    Lee el archivo CSV y devuelve los libros como una lista de diccionarios.
    Saltea la fila de encabezados y convierte cada línea en un diccionario.

    Argumentos:
                ruta (str): ruta del archivo CSV
    Retorno:
            list: lista de libros (diccionarios)
    """
    libros = []

    claves_csv = ["isbn", "titulo", "autor", "genero", "anio", "stock", "cantidad_prestamos"]

    archivo = open(ruta, "a")
    archivo.close()

    archivo = open(ruta, "r")  

    lineas = archivo.readlines()  

    for i in range(1, len(lineas)):  # arranco en 1 para saltear encabezados

        linea = lineas[i].strip("\n")  # saco el salto de línea del final y separo por las comas
        valores = linea.split(",") 

        libro = cargar_diccionario(claves_csv, valores)  

        # pasamos el valor a int
        libro["anio"] = int(libro["anio"])
        libro["stock"] = int(libro["stock"])
        libro["cantidad_prestamos"] = int(libro["cantidad_prestamos"])

        libros.append(libro)  

    archivo.close()  

    return libros

def mostrar_libros(lista: list) -> None:
    """
    Muestra por consola una lista con todos sus datos.

    Argumentos:
                lista (list): lista de datos
    Retorno:
            None: muestra por consola
    """
    for i in range(len(lista)):         
        libro = lista[i]

        for clave, valor in libro.items():   # recorro los datos del libro (calve:valor)
            print(clave, ":", valor)

        print("--------------------")   

def registrar_prestamo_devolucion(lista: list) -> None:
    """
    Muestra los libros, pide un ISBN y registra un préstamo o una devolución.

    Argumentos:
                lista (list): lista de libros
    Retorno:
            None
    """
    mostrar_libros(lista)                   

    isbn = input("Ingrese el ISBN: ")

    if isbn_existe(isbn, lista) == False:   # valido que exista el isbn con otra funcion
        print("ISBN no encontrado.")

    else:
        operacion = input("Ingrese P (préstamo) o D (devolución): ")
        operacion = normalizar_texto(operacion)

        for i in range(len(lista)):
            if lista[i]["isbn"] == isbn:    # busco el libro 

                if operacion == "P":
                    if lista[i]["stock"] > 0:   # valido el stock
                        lista[i]["stock"] = lista[i]["stock"] - 1
                        lista[i]["cantidad_prestamos"] = lista[i]["cantidad_prestamos"] + 1  
                        print("Préstamo registrado.")
                    else:
                        print("No hay stock disponible.")

                elif operacion == "D":
                    lista[i]["stock"] = lista[i]["stock"] + 1
                    print("Devolución registrada.")

                else:
                    print("Opción inválida.")


    guardar_libros_csv("libros.csv", lista)  # guardo los cambios

#############     -----  ESTADISTICAS   -----

def contar_sin_stock(lista: list) -> int:
    """
    Compara el stock de un libro con 0.

    Argumentos:
                lista (list): lista de libros
    Retorno:
            int: cantidad de libros con stock 0
    """
    contador = 0

    for i in range(len(lista)):
        if lista[i]["stock"] == 0:      
            contador += 1     

    return contador

def porcentaje_nunca_prestados(lista: list) -> float:
    """
    Calcula el porcentaje de libros que nunca fueron prestados.

    Argumentos:
                lista (list): lista de libros
    Retorno:
            float: porcentaje de libros con 0 préstamos
    """
    contador = 0

    for i in range(len(lista)):
        if lista[i]["cantidad_prestamos"] == 0:
            contador += 1

    if len(lista) == 0:
        print("No hay libros cargados.")
        porcentaje = 0
    else:
        porcentaje = contador / len(lista) * 100

    return porcentaje

def promedio_antiguedad(lista: list) -> float:
    """
    Calcula el promedio de antigüedad de los libros.

    Argumentos:
                lista (list): lista de libros
    Retorno:
            float: promedio de años de antigüedad
    """
    acumulador = 0
    promedio = 0

    for i in range(len(lista)):                     
        antiguedad = 2026 - lista[i]["anio"]       # calculamos la antiguedad
        acumulador += antiguedad        

    if len(lista) == 0:                             
        print("NO DISPONIBLE EN LISTA VACIA.")
    else:
        promedio = acumulador / len(lista)          

    return promedio

def libro_mas_solicitado(lista:list)->str:
    """
    Busca el libro con mas cantidad de prestamos

    Argumentos:
                lista (list):lista de libros
    Retorno:
            str: libro mas solicitado
    """
    mayor = -1  # en -1 para ser superado por el primer valor

    titulo_mayor = ""

    for i in range(len(lista)):
        if lista[i]["cantidad_prestamos"] > mayor:
            mayor = lista[i]["cantidad_prestamos"]
            titulo_mayor = lista[i]["titulo"]

    return titulo_mayor

def genero_mas_prestado(lista:list)->str:
    """
    busca y retorna el genero con mayor cantidad de prestamos realizados

    Argumentos:
                lista: lista en la que busca la categoria
    Retorno:
            str: categoria mas prestada
    """
    totales = {"CIENCIA FICCION": 0, "THRILLER": 0, "CLASICOS": 0, "FANTASIA": 0, "HISTORIA": 0}

    for i in range(len(lista)):
        genero =lista[i]["genero"]
        totales[genero] += lista[i]["cantidad_prestamos"]

    mayor = -1
    genero_mayor = ""

    for genero, total in totales.items():
        if total > mayor:
            mayor = total
            genero_mayor = genero

    return genero_mayor

def ordenar_lista(lista:list, campo: str, orden: str)->None:
    """
    ordena una lista segun el campo y el orden asignados por el usuario.

    Argumentos: 
                Lista (list): lista a ordenar
                campo (str): referencia para ordenar
                orden (str): la forma en la se ordena
    Retorno:
            None: trabaja sobre la referencia de la lista, no es necesario devolverla
    """

    for i in range(len(lista) - 1):
        for j in range(len(lista) - 1):

            if orden == "ASC":
                if lista[j][campo] > lista[j + 1][campo]:
                    auxiliar = lista[j]
                    lista[j] = lista[j + 1]
                    lista[j + 1] = auxiliar 

            if orden == "DESC":
                if lista[j][campo] < lista[j + 1][campo]:
                    auxiliar = lista[j]
                    lista[j] = lista[j + 1]
                    lista[j + 1] = auxiliar 

    
#############     -----  VALIDACIONES   -----

def es_numero(dato:str)-> bool:
    """
    Verifica que no haya espacios vacios y que los elementos sean numericos.

    Argumentos: 
                dato(str): dato a validar
    Retorno: 
            booleano: True (si es valido) False (si no lo es)
    """

    es_valido = True

    if len(dato) == 0:
        es_valido = False
    

    for caracter in dato:
        if caracter < '0' or caracter > '9':
            es_valido = False

    return es_valido

def validar_largo(dato:str)-> bool:  
    
    """

    Valida que el dato tenga entre 3 y 50 caracteres

    Argumentos: 
                dato (string): dato a validar
    Retorno:   
            bool: True (si es valido) False (si no lo es)

    """

    es_valido = True

    largo = len(dato)

    if largo < 3 or largo > 50:

        es_valido = False

    return es_valido

def validar_genero(dato:str) -> bool:
    """
    Valida que el género sea permitido.
    
    Argumentos: 
                dato (str): dato
    Retorno:   
                bool: True (si es valido) False (si no lo es)

    
    """
    generos = ["CIENCIA FICCION", "THRILLER", "CLASICOS", "FANTASIA", "HISTORIA"]

    es_valido = True

    dato = normalizar_texto(dato) # utilizas la funcion normalizar para convertir todo en mayusculas

    if dato in generos:
        es_valido = True
    else:
        es_valido = False

    return es_valido

def validar_anio(dato:str)->bool:
    """
    Valida el año ingresado.

    Argumentos: 
                dato (str): año a validar
    Retorno: 
            bool: True (si es valido) False (si no lo es)

    """
    es_valido = True
    if es_numero(dato) == False:
        es_valido = False
    elif int(dato) <= 1500 or int(dato) > 2026:
        es_valido = False

    return es_valido

def validar_mayor_a_cero(dato:str)->bool:    
    """     
    Valida que el dato sea igual o mayor a 0

    Argumentos: 

                dato (str): datp a compara con 0.

    Retorno: 

            bool: True (si es valido) False (si no lo es)

    """

    es_valido = True
    if es_numero(dato) == False:
        es_valido = False
    elif int(dato) < 0:
        es_valido = False

    return es_valido

def validar_diccionario(diccionario:dict)->bool:
    """
    junta distintas validaciones y verifica un diccionario entero.

    Argumentos:
                diccionario (dict): diccionario a validar
    Retorno:
            bool: True (si es valido) False (si no lo es) 

    """

    es_valido = True

    for clave, valor in diccionario.items():

        if clave == "titulo":

            if validar_largo(valor) == False:

                es_valido = False

                print("Error, formato del titulo incorrecto")

                break
            
            elif "," in valor:

                es_valido = False

                print("Error, el título no puede contener comas")  # para que no ingresen comas (,)

                break

        elif clave == "autor":

            if validar_largo(valor) == False:

                es_valido = False

                print("Error, formato del autor incorrecto")

                break

            elif "," in valor:

                es_valido = False

                print("Error, el autor no puede contener comas")

                break

        elif clave == "genero":

            if validar_genero(valor) == False:

                es_valido = False

                print("Error, formato del genero incorrecto")

                break


        elif clave == "anio":

            if validar_anio(valor) == False:

                es_valido = False

                print("Error, formato del año incorrecto")

                break

        elif clave == "stock":

            if validar_mayor_a_cero(valor) == False:

                es_valido = False

                print("Error, formato del stock incorrecto")

                break



    return es_valido

def isbn_existe(isbn: str, libros: list) -> bool:
    """
    
    Verifica si el ISBN ya pertenece a algún libro de la lista.

    Argumentos:
                isbn (str): ISBN a buscar
                libros (list): lista de libros
    Retorno:
            bool: True si ya existe, False si no
    
    """

    existe = False

    for i in range(len(libros)):
        if libros[i]["isbn"] == isbn:
            existe = True

    return existe


