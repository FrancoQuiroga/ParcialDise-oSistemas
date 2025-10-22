from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.entidades.personal.trabajador import Trabajador

class Plantacion:
    """Entidad Plantacion - representa una plantacion agricola."""
    
    def __init__(
        self, 
        nombre: str, 
        superficie: float, 
        agua: int
    ):
        self._nombre = nombre
        self._superficie = superficie
        self._agua = agua
        self._cultivos: List['Cultivo'] = []
        self._trabajadores: List['Trabajador'] = []  # US-017

    def get_nombre(self) -> str:
        return self._nombre
    
    def set_nombre(self, nombre: str) -> None:
        self._nombre = nombre
    
    def get_superficie(self) -> float:
        return self._superficie
    
    def set_superficie(self, superficie: float) -> None:
        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")
        self._superficie = superficie
    
    def get_agua(self) -> int:
        return self._agua
    
    def set_agua(self, agua: int) -> None:
        if agua < 0:
            raise ValueError("agua no puede ser negativa")
        self._agua = agua
    
    def get_cultivos(self) -> List['Cultivo']:
        return self._cultivos.copy()  # Defensive copy
    
    def agregar_cultivo(self, cultivo: 'Cultivo') -> None:
        """Agrega un cultivo a la plantacion."""
        self._cultivos.append(cultivo)
    
    def agregar_cultivos(self, cultivos: List['Cultivo']) -> None:
        """Agrega multiples cultivos a la plantacion."""
        self._cultivos.extend(cultivos)
    def get_trabajadores(self) -> List['Trabajador']:
        return self._trabajadores.copy()  # Defensive copy
    
    def agregar_trabajador(self, trabajador: 'Trabajador') -> None:
        """Agrega un trabajador a la plantacion."""
        self._trabajadores.append(trabajador)
    
    def set_trabajadores(self, trabajadores: List['Trabajador']) -> None:
        """Establece la lista completa de trabajadores (US-017)."""
        self._trabajadores = trabajadores.copy()  # Defensive copy
    
    def __str__(self) -> str:
        return (f"Plantacion(nombre='{self._nombre}', "
                f"superficie={self._superficie}m², "
                f"agua={self._agua}L, "
                f"cultivos={len(self._cultivos)}, "
                f"trabajadores={len(self._trabajadores)})")
    
    def __repr__(self) -> str:
        return self.__str__()