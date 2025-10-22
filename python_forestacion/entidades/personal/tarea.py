from datetime import date
from typing import TYPE_CHECKING

class Tarea:
    """Entidad Tarea - trabajo asignado a un trabajador."""
    
    def __init__(
        self,
        id: int,
        fecha_programada: date,
        descripcion: str,
        estado: str = "pendiente"
    ):
        self._id = id
        self._fecha_programada = fecha_programada
        self._descripcion = descripcion
        self._estado = estado
    
    def get_id(self) -> int:
        return self._id
    
    def get_fecha_programada(self) -> date:
        return self._fecha_programada
    
    def set_fecha_programada(self, fecha: date) -> None:
        self._fecha_programada = fecha
    
    def get_descripcion(self) -> str:
        return self._descripcion
    
    def set_descripcion(self, descripcion: str) -> None:
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripcion no puede estar vacia")
        self._descripcion = descripcion
    
    def get_estado(self) -> str:
        return self._estado
    
    def completar(self) -> None:
        """Marca la tarea como completada."""
        self._estado = "completada"
    
    def esta_pendiente(self) -> bool:
        """Verifica si la tarea esta pendiente."""
        return self._estado == "pendiente"
    
    def __str__(self) -> str:
        return (f"Tarea(id={self._id}, fecha={self._fecha_programada}, "
                f"descripcion='{self._descripcion}', estado='{self._estado}')")
    
    def __repr__(self) -> str:
        return self.__str__()