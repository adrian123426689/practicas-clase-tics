registros = []
salir = False

while salir == False:
    print("===== MENU PRINCIPAL =====")
    print("1. Agregar registros")
    print("2. Consultar registros")
    print("3. Buscar registros")
    print("4. Modificar registros")
    print("5. Eliminar registros")
    print("6. Contar registros")
    print("7. Ordenar informacion")
    print("8. Busqueda por criterio")
    print("9. Reporte general")
    print("10. Salir del sistema")
    print("============================")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        print("Agregar registro")
        id_reg = input("ID o codigo: ")
        nombre = input("Nombre: ")
        categoria = input("Categoria: ")
        precio = float(input("Precio: "))
        calificacion = float(input("Calificacion: "))

        registro = {
            "id": id_reg,
            "nombre": nombre,
            "categoria": categoria,
            "precio": precio,
            "calificacion": calificacion
        }
        registros.append(registro)
        print("Registro agregado con exito")

    elif opcion == "2":
        print("Consultar registros")
        if len(registros) == 0:
            print("No hay registros guardados")
        else:
            i = 0
            while i < len(registros):
                r = registros[i]
                print("ID:", r["id"], "| Nombre:", r["nombre"], "| Categoria:", r["categoria"], "| Precio:", r["precio"], "| Calificacion:", r["calificacion"])
                i = i + 1

    elif opcion == "3":
        print("Buscar registro")
        print("1. Buscar por ID")
        print("2. Buscar por nombre")
        tipo = input("Elige opcion: ")

        encontrado = False
        i = 0

        if tipo == "1":
            buscar_id = input("Escribe el ID: ")
            while i < len(registros):
                if registros[i]["id"] == buscar_id:
                    r = registros[i]
                    print("Encontrado -> ID:", r["id"], "| Nombre:", r["nombre"], "| Categoria:", r["categoria"], "| Precio:", r["precio"], "| Calificacion:", r["calificacion"])
                    encontrado = True
                i = i + 1
        elif tipo == "2":
            buscar_nombre = input("Escribe el nombre: ")
            while i < len(registros):
                if registros[i]["nombre"] == buscar_nombre:
                    r = registros[i]
                    print("Encontrado -> ID:", r["id"], "| Nombre:", r["nombre"], "| Categoria:", r["categoria"], "| Precio:", r["precio"], "| Calificacion:", r["calificacion"])
                    encontrado = True
                i = i + 1
        else:
            print("Opcion de busqueda no valida")

        if encontrado == False and (tipo == "1" or tipo == "2"):
            print("No se encontro el registro")

    elif opcion == "4":
        print("Modificar registro")
        buscar_id = input("Escribe el ID del registro a modificar: ")
        encontrado = False
        i = 0

        while i < len(registros):
            if registros[i]["id"] == buscar_id:
                encontrado = True
                print("Deja vacio si no quieres cambiar ese dato")
                nuevo_nombre = input("Nuevo nombre: ")
                nueva_categoria = input("Nueva categoria: ")
                nuevo_precio = input("Nuevo precio: ")
                nueva_calif = input("Nueva calificacion: ")

                if nuevo_nombre != "":
                    registros[i]["nombre"] = nuevo_nombre
                if nueva_categoria != "":
                    registros[i]["categoria"] = nueva_categoria
                if nuevo_precio != "":
                    registros[i]["precio"] = float(nuevo_precio)
                if nueva_calif != "":
                    registros[i]["calificacion"] = float(nueva_calif)

                print("Registro modificado")
            i = i + 1

        if encontrado == False:
            print("Registro no encontrado")

    elif opcion == "5":
        print("Eliminar registro")
        eliminar_id = input("Escribe el ID del registro a eliminar: ")
        eliminado = False
        i = 0

        while i < len(registros):
            if registros[i]["id"] == eliminar_id:
                registros.pop(i)
                eliminado = True
                print("Registro eliminado")
                break
            i = i + 1

        if eliminado == False:
            print("Registro no encontrado")

    elif opcion == "6":
        print("Contar registros")
        print("Total de registros:", len(registros))

    elif opcion == "7":
        print("Ordenar informacion")
        print("1. Por nombre")
        print("2. Por precio")
        print("3. Por calificacion")
        criterio = input("Elige criterio: ")

        n = len(registros)
        i = 0
        while i < n:
            j = 0
            while j < n - 1:
                cambiar = False
                if criterio == "1":
                    if registros[j]["nombre"] > registros[j + 1]["nombre"]:
                        cambiar = True
                elif criterio == "2":
                    if registros[j]["precio"] > registros[j + 1]["precio"]:
                        cambiar = True
                elif criterio == "3":
                    if registros[j]["calificacion"] > registros[j + 1]["calificacion"]:
                        cambiar = True

                if cambiar == True:
                    aux = registros[j]
                    registros[j] = registros[j + 1]
                    registros[j + 1] = aux
                j = j + 1
            i = i + 1

        print("Registros ordenados:")
        k = 0
        while k < len(registros):
            r = registros[k]
            print("ID:", r["id"], "| Nombre:", r["nombre"], "| Categoria:", r["categoria"], "| Precio:", r["precio"], "| Calificacion:", r["calificacion"])
            k = k + 1

    elif opcion == "8":
        print("Busqueda por criterio (categoria)")
        cat = input("Escribe la categoria: ")
        encontrado = False
        i = 0

        while i < len(registros):
            if registros[i]["categoria"] == cat:
                r = registros[i]
                print("ID:", r["id"], "| Nombre:", r["nombre"], "| Categoria:", r["categoria"], "| Precio:", r["precio"], "| Calificacion:", r["calificacion"])
                encontrado = True
            i = i + 1

        if encontrado == False:
            print("No hay registros en esa categoria")

    elif opcion == "9":
        print("Reporte general")
        total = len(registros)
        print("Cantidad total de registros:", total)

        if total > 0:
            suma_precios = 0
            suma_calif = 0
            i = 0
            while i < total:
                suma_precios = suma_precios + registros[i]["precio"]
                suma_calif = suma_calif + registros[i]["calificacion"]
                i = i + 1

            promedio_precio = suma_precios / total
            promedio_calif = suma_calif / total
            print("Suma total de precios:", suma_precios)
            print("Promedio de precio:", promedio_precio)
            print("Promedio de calificacion:", promedio_calif)

    elif opcion == "10":
        print("Saliendo del sistema adios")
        salir = True

    else:
        print("Opcion no valida")