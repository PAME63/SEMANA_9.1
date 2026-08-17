class Producto:
    """Representa un producto disponible en el restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float) -> None:
        self.codigo: str = codigo
        self.nombre: str = nombre
        self.categoria: str = categoria
        self.precio: float = precio

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El código del producto no puede estar vacío.")
        self._codigo = valor.strip().upper()

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("La categoría del producto no puede estar vacía.")
        self._categoria = valor.strip().capitalize()

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor: float) -> None:
        try:
            valor_float = float(valor)
        except (TypeError, ValueError):
            raise ValueError("El precio debe ser un valor numérico.")
        if valor_float < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._precio = valor_float

    def __str__(self) -> str:
        return (f"[{self.codigo}] {self.nombre} - {self.categoria} "
                f"- ${self.precio:.2f}")

    def __repr__(self) -> str:
        return (f"Producto(codigo={self.codigo!r}, nombre={self.nombre!r}, "
                f"categoria={self.categoria!r}, precio={self.precio!r})")