"""
Módulo: main.py
Punto de arranque del sistema. Muestra el menú, solicita información
mediante consola, crea los objetos necesarios y utiliza los métodos
proporcionados por el servicio Restaurante.
"""

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


def mostrar_menu(restaurante: Restaurante) -> None:
    """Muestra el menú principal a partir de la tupla y el diccionario del servicio."""
    print("=" * 40)
    print("        SISTEMA DE RESTAURANTE")
    print("=" * 40)
    for opcion in restaurante.OPCIONES_MENU_PRINCIPAL:
        descripcion = restaurante.DESCRIPCION_OPCIONES[opcion]
        print(f"{opcion}. {descripcion}")
        if opcion in (5, 7):
            print("-" * 40)
    print("=" * 40)


def solicitar_texto(mensaje: str) -> str:
    valor = input(mensaje).strip()
    if not valor:
        raise ValueError("El valor ingresado no puede estar vacío.")
    return valor


def solicitar_precio(mensaje: str) -> float:
    valor = input(mensaje).strip()
    try:
        return float(valor)
    except ValueError:
        raise ValueError("El precio debe ser un número válido.")


def registrar_producto(restaurante: Restaurante) -> None:
    print("\n--- Registrar producto ---")
    try:
        codigo = solicitar_texto("Código: ")
        nombre = solicitar_texto("Nombre: ")
        categoria = solicitar_texto("Categoría: ")
        precio = solicitar_precio("Precio: ")
        producto = Producto(codigo, nombre, categoria, precio)
        restaurante.registrar_producto(producto)
        print(f"Producto registrado correctamente: {producto}")
    except ValueError as error:
        print(f"Error al registrar el producto: {error}")


def buscar_producto(restaurante: Restaurante) -> None:
    print("\n--- Buscar producto ---")
    try:
        codigo = solicitar_texto("Código a buscar: ")
        producto = restaurante.buscar_producto(codigo)
        if producto is None:
            print("No se encontró ningún producto con ese código.")
        else:
            print(f"Producto encontrado: {producto}")
    except ValueError as error:
        print(f"Error en la búsqueda: {error}")


def actualizar_producto(restaurante: Restaurante) -> None:
    print("\n--- Actualizar producto ---")
    try:
        codigo = solicitar_texto("Código del producto a actualizar: ")
        print("Deje en blanco los campos que no desea modificar.")
        nombre = input("Nuevo nombre: ").strip() or None
        categoria = input("Nueva categoría: ").strip() or None
        precio_texto = input("Nuevo precio: ").strip()
        precio = float(precio_texto) if precio_texto else None
        producto = restaurante.actualizar_producto(
            codigo, nombre=nombre, categoria=categoria, precio=precio
        )
        print(f"Producto actualizado correctamente: {producto}")
    except ValueError as error:
        print(f"Error al actualizar el producto: {error}")


def eliminar_producto(restaurante: Restaurante) -> None:
    print("\n--- Eliminar producto ---")
    try:
        codigo = solicitar_texto("Código del producto a eliminar: ")
        if restaurante.eliminar_producto(codigo):
            print("Producto eliminado correctamente.")
        else:
            print("No se encontró ningún producto con ese código.")
    except ValueError as error:
        print(f"Error al eliminar el producto: {error}")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- Listado de productos ---")
    productos = restaurante.listar_productos()
    if not productos:
        print("No hay productos registrados.")
        return
    for producto in productos:
        print(f"  {producto}")


def registrar_usuario(restaurante: Restaurante) -> None:
    print("\n--- Registrar usuario ---")
    try:
        identificacion = solicitar_texto("Identificación: ")
        nombre = solicitar_texto("Nombre: ")
        correo = solicitar_texto("Correo: ")
        usuario = Usuario(identificacion, nombre, correo)
        restaurante.registrar_usuario(usuario)
        print(f"Usuario registrado correctamente: {usuario}")
    except ValueError as error:
        print(f"Error al registrar el usuario: {error}")


def listar_usuarios(restaurante: Restaurante) -> None:
    print("\n--- Listado de usuarios ---")
    usuarios = restaurante.listar_usuarios()
    if not usuarios:
        print("No hay usuarios registrados.")
        return
    for usuario in usuarios:
        print(f"  {usuario}")


def mostrar_categorias(restaurante: Restaurante) -> None:
    print("\n--- Categorías registradas ---")
    categorias = restaurante.obtener_categorias()
    if not categorias:
        print("No hay categorías registradas todavía.")
        return
    for categoria in sorted(categorias):
        print(f"  - {categoria}")


def main() -> None:
    restaurante = Restaurante()

    # Diccionario que asocia cada opción del menú con la función a ejecutar.
    acciones = {
        1: registrar_producto,
        2: buscar_producto,
        3: actualizar_producto,
        4: eliminar_producto,
        5: listar_productos,
        6: registrar_usuario,
        7: listar_usuarios,
        8: mostrar_categorias,
    }

    while True:
        mostrar_menu(restaurante)
        opcion_texto = input("Seleccione una opción: ").strip()

        try:
            opcion = int(opcion_texto)
        except ValueError:
            print("Debe ingresar un número de opción válido.\n")
            continue

        if opcion not in restaurante.OPCIONES_MENU_PRINCIPAL:
            print("Opción no válida. Intente nuevamente.\n")
            continue

        if opcion == 9:
            print("Gracias por usar el Sistema de Restaurante. ¡Hasta pronto!")
            break

        accion = acciones[opcion]
        accion(restaurante)
        print()


if __name__ == "__main__":
    main()