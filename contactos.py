contactos = {}

nombre = input("Ingrese el nombre de su contacto")
correo = input("Ingrese el correo de su contacto")

telefono1 = input("Ingrese el primer teléfono")
telefono2 = input("Ingrese el segundo teléfono de su contacto")

contactos[nombre] = {
    "Correo" : correo,
    "Telefonos" : [telefono1, telefono2]
}

buscar_contacto = input("Ingrese el contacto que desea buscar")

for name, info in contactos.items():
    if buscar_contacto in contactos:
        info = contactos[buscar_contacto]
        print(buscar_contacto, "-", info["Correo"], info["Telefonos"])
    else:
        print("Contacto no encontrado")