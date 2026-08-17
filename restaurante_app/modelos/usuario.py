"""
Módulo: usuario.py
Contiene la clase Usuario, que representa de forma general a las
personas registradas en el sistema (identificación, nombre y correo).

Esta clase se mantiene general de forma intencional para permitir que,
en semanas posteriores, el proyecto evolucione hacia una jerarquía de
usuarios (clientes, empleados, administradores) sin romper su diseño.
"""


class Usuario:
    """Representa a una persona registrada en el sistema."""

    def __init__(self, identificacion: str, nombre: str, correo: str) -> None:
        self.identificacion: str = identificacion
        self.nombre: str = nombre
        self.correo: str = correo

    @property
    def identificacion(self) -> str:
        return self._identificacion

    @identificacion.setter
    def identificacion(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("La identificación del usuario no puede estar vacía.")
        self._identificacion = valor.strip()

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre del usuario no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        if not isinstance(valor, str) or "@" not in valor:
            raise ValueError("El correo del usuario no es válido.")
        self._correo = valor.strip()

    def __str__(self) -> str:
        return f"[{self.identificacion}] {self.nombre} - {self.correo}"

    def __repr__(self) -> str:
        return (f"Usuario(identificacion={self.identificacion!r}, "
                f"nombre={self.nombre!r}, correo={self.correo!r})")