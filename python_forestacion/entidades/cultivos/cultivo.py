from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

class Cultivo(ABC):
    """Interfaz base para todos los cultivos del sistema."""
    
    def __init__(self, id: int, superficie: float, agua: int):
        self._id = id
        self._superficie = superficie
        self._agua = agua
    
    def get_id(self) -> int:
        return self._id
    
    def get_superficie(self) -> float:
        return self._superficie
    
    def get_agua(self) -> int:
        return self._agua
    
    def set_agua(self, agua: int) -> None:
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")
        self._agua = agua
    
    @abstractmethod
    def __str__(self) -> str:
        pass
    
    @abstractmethod
    def __repr__(self) -> str:
        pass