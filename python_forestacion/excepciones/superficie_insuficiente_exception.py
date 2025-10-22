from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from forestacion_exception import ForestacionException
from python_forestacion.excepciones.forestacion_exception import ForestacionException

class SuperficieInsuficienteException(ForestacionException):
    """Excepcion para cuando no hay superficie suficiente."""
    
    def __init__(
        self, 
        user_message: str, 
        technical_message: str,
        superficie_requerida: float,
        superficie_disponible: float,
        contexto: str = None
    ):
        super().__init__(user_message, technical_message, contexto)
        self._superficie_requerida = superficie_requerida
        self._superficie_disponible = superficie_disponible
    
    def get_superficie_requerida(self) -> float:
        return self._superficie_requerida
    
    def get_superficie_disponible(self) -> float:
        return self._superficie_disponible
    
    def get_full_message(self) -> str:
        base = super().get_full_message()
        return f"{base} | Requerida: {self._superficie_requerida}m² | Disponible: {self._superficie_disponible}m²"