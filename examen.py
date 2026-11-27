
import funciones


claves = ["titulo", "autor", "genero", "anio", "stock"]

mensajes = ["Titulo: ", "Autor: ", "Genero: ", "Anio: ", "Stock: "]

dic_libros = funciones.cargar_libros_desde_csv("libros.csv")



mensaje_principal = '''
1. ALTA DE LIBRO
2. REGISTRAR PRESTAMO O DEVOLUCION
3. CONSULTAR ESTADISTICAS
4. MOSTRAR CATALOGO
5. SALIR

Elegí una opción: '''


opcion = input(mensaje_principal)

while True:

        match opcion:

                case "1":

                        diccionario_valido = False  #arranca en False para que el while entre la primera

                        while diccionario_valido == False:

                                datos = funciones.ingresar_datos(mensajes) 

                                
                                datos[0] = funciones.normalizar_texto(datos[0])   
                                datos[1] = funciones.normalizar_texto(datos[1])  # normalizamos el texto
                                datos[2] = funciones.normalizar_texto(datos[2]) 

                                libro = funciones.cargar_diccionario(claves, datos)   


                                diccionario_valido = funciones.validar_diccionario(libro) #validamos
                       

                        libro["anio"] = int(libro["anio"])
                        libro["stock"] = int(libro["stock"])

                        isbn = funciones.generar_isbn()
                        while funciones.isbn_existe(isbn, dic_libros) == True:
                                isbn = funciones.generar_isbn()
                        libro.update({"isbn": isbn, "cantidad_prestamos": 0})
                        dic_libros.append(libro)     

                        funciones.guardar_libros_csv("libros.csv", dic_libros)       # las guardo en el csv      

 
                case "2":

                        print("REGISTRAR PRESTAMO O DEVOLUCION")

                        funciones.registrar_prestamo_devolucion(dic_libros)

                case "3":

                        print("Libros sin stock:", funciones.contar_sin_stock(dic_libros))

                        print("Porcentaje de libros sin prestamos:", funciones.porcentaje_nunca_prestados(dic_libros))

                        print("Promedio de antiguedad:", funciones.promedio_antiguedad(dic_libros))

                        print("Libro más solicitado:", funciones.libro_mas_solicitado(dic_libros))

                        print("El genero más solicitado:", funciones.genero_mas_prestado(dic_libros))


                case "4":

                        campo = (input("Ordenar por (TITULO / ANIO / GENERO): ")).lower()

                        while (campo in ["titulo", "anio", "genero"]) == False:
                                print("Opción inválida.")
                                campo = (input("Ordenar por (TITULO / ANIO / GENERO): ")).lower()
                        
                        orden = funciones.normalizar_texto(input("ingrese el tipo de orden a implementar ('ASC') Ascendente, ('DESC') Descendente: "))
                        while orden != "DESC" and orden != "ASC":
                                print("Opción inválida.")
                                orden = funciones.normalizar_texto(input("ingrese el tipo de orden a implementar ('ASC') Ascendente, ('DESC') Descendente: "))


                        funciones.ordenar_lista(dic_libros, campo, orden)

                        funciones.mostrar_libros(dic_libros)


                case "5":

                        print("Hasta luego!")

                        break

                case _:

                        print("Error. Opcion invalida.")

                
        opcion = input(mensaje_principal)
        

