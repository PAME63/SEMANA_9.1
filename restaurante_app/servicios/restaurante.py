"""
Módulo: restaurante.py
Contiene la clase Restaurante, encargada de administrar las colecciones
de Producto y Usuario, así como los registros, búsquedas, actualizaciones,
eliminaciones y demás reglas necesarias del sistema.

Estructuras de datos utilizadas y su justificación:

- list  : self._productos y self._usuarios administran colecciones
          dinámicas de objetos que crecen o se reducen mientras el
          programa se ejecuta (registrar, eliminar, listar).
- tuple : OPCIONES_MENU_PRINCIPAL representa las opciones disponibles
          del menú principal. Es información que debe permanecer
          estable durante toda la ejecución del programa.
- dict  : DESCRIPCION_OPCIONES asocia cada número de opción del menú
          (clave) con su descripción (valor), una relación clara de
          clave -> valor utilizada por main.py para mostrar el menú.
- set   : obtener_categorias() devuelve un conjunto con las categorías
          únicas de los productos registrados, evitando duplicados.
"""

from typing import Dict, List, Optional, Set, Tuple

from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    """Servicio encargado de administrar productos y usuarios del restaurante."""

    # Tupla: información estable durante la ejecución (no cambia en tiempo de ejecución).
    OPCIONES_MENU_PRINCIPAL: Tuple[int, ...] = (1, 2, 3, 4, 5, 6, 7, 8, 9)

    # Diccionario: relación clave (número de opción) -> valor (descripción de la opción).
    DESCRIPCION_OPCIONES: Dict[int, str] = {
        1: "Registrar producto",
        2: "Buscar producto",
        3: "Actualizar producto",
        4: "Eliminar producto",
        5: "Listar productos",
        6: "Registrar usuario",
        7: "Listar usuarios",
        8: "Mostrar categorías",
        9: "Salir",
    }

    def __init__(self) -> None:
        # Listas: colecciones dinámicas administradas internamente por el servicio.
        self._productos: List[Producto] = []
        self._usuarios: List[Usuario] = []

    # ------------------------------------------------------------------
    # Gestión de productos
    # ------------------------------------------------------------------
    def registrar_producto(self, producto: Producto) -> None:
        """Registra un producto nuevo, evitando códigos duplicados."""
        if self.buscar_producto(producto.codigo) is not None:
            raise ValueError(f"Ya existe un producto con el código '{producto.codigo}'.")
        self._productos.append(producto)

    def buscar_producto(self, codigo: str) -> Optional[Producto]:
        """Busca un producto por código. Devuelve None si no existe."""
        codigo_normalizado = codigo.strip().upper()
        for producto in self._productos:
            if producto.codigo == codigo_normalizado:
                return producto
        return None

    def actualizar_producto(
        self,
        codigo: str,
        nombre: Optional[str] = None,
        categoria: Optional[str] = None,
        precio: Optional[float] = None,
    ) -> Producto:
        """Actualiza los datos de un producto existente."""
        producto = self.buscar_producto(codigo)
        if producto is None:
            raise ValueError(f"No existe un producto con el código '{codigo}'.")
        if nombre:
            producto.nombre = nombre
        if categoria:
            producto.categoria = categoria
        if precio is not None:
            producto.precio = precio
        return producto

    def eliminar_producto(self, codigo: str) -> bool:
        """Elimina un producto por código. Devuelve True si fue eliminado."""
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False
        self._productos.remove(producto)
        return True

    def listar_productos(self) -> List[Producto]:
        """Devuelve una copia de la lista de productos registrados."""
        return list(self._productos)

    def obtener_categorias(self) -> Set[str]:
        """Devuelve un conjunto con las categorías únicas de productos."""
        return {producto.categoria for producto in self._productos}

    # ------------------------------------------------------------------
    # Gestión de usuarios
    # ------------------------------------------------------------------
    def registrar_usuario(self, usuario: Usuario) -> None:
        """Registra un usuario nuevo, evitando identificaciones duplicadas."""
        if self.buscar_usuario(usuario.identificacion) is not None:
            raise ValueError(
                f"Ya existe un usuario con la identificación '{usuario.identificacion}'."
            )
        self._usuarios.append(usuario)

    def buscar_usuario(self, identificacion: str) -> Optional[Usuario]:
        """Busca un usuario por identificación. Devuelve None si no existe."""
        identificacion_normalizada = identificacion.strip()
        for usuario in self._usuarios:
            if usuario.identificacion == identificacion_normalizada:
                return usuario
        return None

    def listar_usuarios(self) -> List[Usuario]:
        """Devuelve una copia de la lista de usuarios registrados."""
        return list(self._usuarios)