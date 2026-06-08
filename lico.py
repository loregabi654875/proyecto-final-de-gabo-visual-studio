#licoreria gabos
# by gabriel
usuarios = {
    "admin": {"password": "1234", "admin": True}
}

productos = [
    {"nombre": "wisky jhonny walker", "precio": 500, "stock": 120, "categoria": "licor"},
    {"nombre": "ron bacardi", "precio": 300, "stock": 80, "categoria": "licor"},
    {"nombre": "vodcka adulterado", "precio": 100, "stock": 50, "categoria": "licor"},
    {"nombre": "cerveza paceña", "precio": 20, "stock": 200, "categoria": "cerveza"},
    {"nombre": "tequila de chocolate", "precio": 400, "stock": 30, "categoria": "licor"},
    
    {"nombre": "marbolo rojo", "precio": 19, "stock": 350, "categoria": "cigarro"},
    {"nombre": "lucky strike", "precio": 25, "stock": 200, "categoria": "cigarro"},
    {"nombre": "camell", "precio": 22, "stock": 350,"categoria": "cigarro1"},
    {"nombre": "master", "precio": 6, "stock": 522, "categoria": "cigarro"},
  ]

# aqui las funciones by gabinsky

def registrar():
    print("n--- Registro ---")
    user = input("usuario: ")
    password = input("contraseña: ")

    if user in usuarios:
        print("usuario ya existe")
    else:
        usuarios[user] = {"password": password, "admin": False}
        print("usuario registrado")


def login():
    print("n--- Registro ---")
    user = input("usuario: ")
    password = input("contraseña: ")
    if user in usuarios:
        print("usuario ya existe")
    else:
        usuarios[user] = {"password": password, "admin": False}
        print("usuario registrado")


def login():
    print("n--- Login ---")
    user = input("usuario: ")
    password = input("contraseña: ")

    if user in usuarios and usuarios[user]["password"] == password:
        print(f"bienvenido{user}")
        return user
    else:
        print("usuario o contraseña incorrectos")
        return None
    


# aqui seran mis funciones del cliente

def mostrar_productos():
    print("n--- Productos disponibles ---")
    for i, p in enumerate(productos):
        print(f"{i+1}. {p['nombre']}  ( {p['categoria']})")
        print(f" precio: Bs {p['precio']}")
        print(f" stock: {p['stock']}")
        print("-------")


def comprar():
    mostrar_productos()
    try:
        opcion = int(input("seleccione producto: ")) - 1

        if 0 <= opcion < len(productos):
            if productos[opcion]["stock"] > 0:
                productos[opcion]["stock"] -= 1
                print("compra realizada")
            else:
                print("no hay stock disponible")
        else:
            print("opcion invalida")
    except:
        print("error en la entrada")


def menu_cliente(usuario):
    while True:
        print("n--- Menu Cliente ---")
        print("1. Ver productos")
        print("2. Comprar producto")
        print("3. Cerrar sesion")

        opcion = input("Elige una opcion: ")


        if opcion == "1":
            mostrar_productos()
        elif opcion == "2":
            comprar()
        elif opcion == "3":
            break
        else:
            print("opcion invalida")



# aqui las funciones de admin


def agregar_producto():
    print("n--- Agregar Producto ---")
    nombre = input("nombre: ")
    precio = float(input("precio:"))
    stock = int(input("stock: "))
    categoria = input("categoria (licor/cigarro): ")


    productos.append({
        "nombre": nombre,
        "precio": precio,
        "stock": stock,
        "categoria": categoria
    })

    print("Producto agregado")

def reponer_stock():
    mostrar_productos()
    try:
        opcion = int(input("seleccione producto: ")) - 1
        cantidad = int(input("cantidad a agregar: "))

        if 0 <= opcion < len(productos):
            productos[opcion]["stock"] += cantidad
            print("stock actualizado")
        else:
            print("opcion invalida")
    except:
        print("error en la entrada")


def menu_admin():
    while True:
        print("n--- Menu Admin ---")
        print("1. Ver productos")
        print("2. Agregar producto")
        print("3. Reponer stock")
        print("4. Cerrar sesion")

        opcion = input("Elige una opcion: ")

        if opcion == "1":
            mostrar_productos()
        elif opcion == "2":
            agregar_producto()
        elif opcion == "3":
            reponer_stock()
        elif opcion == "4":
            break
        else:
            print("opcion invalida")


# mi programita ni tan bien hecho pero es el principal jaja


def main():
    while True:
        print("n--- Licoreria gabos ---")
        print("1. Registrar")
        print("2. Iniciar sesion")
        print("3. Salir")


        opcion = input("Seleccione una opcion: ")


        if opcion == "1":
            registrar()

        elif opcion == "2":
            user = login()
            if user:
                if usuarios[user]["admin"]:
                    menu_admin()
                else:
                    menu_cliente(user)


        elif opcion == "3":
            print("Gracias por usar el sistema")
            break

        else:
            print("Opcion invalida")

# ejecutar

if __name__ == "__main__":
    main()

          
