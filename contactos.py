import json

# cargar datos
try:
    with open("contactos.json", "r") as archivo:
        contactos = json.load(archivo)
except:
    contactos = {}

print("Bienvenido al sistema de contactos")

while True:

    print("""
1. Agregar contacto
2. Eliminar contacto
3. Buscar contacto
4. Mostrar todos
5. Salir
""")

    opcion = input("Opción: ")

    # AGREGAR
    if opcion == "1":
        try:
            nombre = input("Nombre: ")
            correo = input("Correo: ")

            telefonos = []
            while True:
                tel = input("Teléfono (o 'fin'): ")
                if tel.lower() == "fin":
                    break
                telefonos.append(tel)

            contactos[nombre] = {
                "correo": correo,
                "telefonos": telefonos
            }

            print("Contacto guardado")

        except:
            print("Error al agregar")
            with open("errores.txt", "a") as archivo:
                archivo.write("Error al agregar contacto\n")

    # ELIMINAR
    elif opcion == "2":
        nombre = input("Nombre a eliminar: ")

        if nombre in contactos:
            del contactos[nombre]
            print("Contacto eliminado")
        else:
            print("Contacto no encontrado")

    # BUSCAR
    elif opcion == "3":
        nombre = input("Nombre a buscar: ")

        if nombre in contactos:
            info = contactos[nombre]

            print("Nombre:", nombre)
            print("Correo:", info["correo"])

            if "telefonos" in info:
                print("Teléfonos:", info["telefonos"])
            else:
                print("Teléfono:", info["telefono"])

        else:
            print("Contacto no encontrado")

    # MOSTRAR TODOS
    elif opcion == "4":
        if len(contactos) == 0:
            print("No hay contactos")
        else:
            for nombre, info in contactos.items():
                print("\nNombre:", nombre)
                print("Correo:", info["correo"])

                if "telefonos" in info:
                    print("Teléfonos:", info["telefonos"])
                else:
                    print("Teléfono:", info["telefono"])

    # SALIR
    elif opcion == "5":
        print("Saliendo...")
        break

    else:
        print("Opción inválida")

    # guardar siempre
    try:
        with open("contactos.json", "w") as archivo:
            json.dump(contactos, archivo)
    except:
        with open("errores.txt", "a") as archivo:
            archivo.write("Error al guardar archivo\n")