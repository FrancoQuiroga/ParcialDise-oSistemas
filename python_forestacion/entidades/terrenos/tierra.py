from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion

class Tierra:
    """Entidad Tierra - representa un terreno forestal catastrado."""
    
    def __init__(
        self, 
        id_padron_catastral: int, 
        superficie: float, 
        domicilio: str
    ):
        self._id_padron_catastral = id_padron_catastral
        self._superficie = superficie
        self._domicilio = domicilio
        self._finca: Optional['Plantacion'] = None
    
    def get_id_padron_catastral(self) -> int:
        return self._id_padron_catastral
    
    def get_superficie(self) -> float:
        return self._superficie
    
    def set_superficie(self, superficie: float) -> None:
        """Setter de superficie con validacion."""
        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")
        self._superficie = superficie
    
    def get_domicilio(self) -> str:
        return self._domicilio
    
    def set_domicilio(self, domicilio: str) -> None:
        self._domicilio = domicilio
    
    def get_finca(self) -> 'Plantacion':
        """Obtiene la plantacion asociada a esta tierra."""
        if self._finca is None:
            raise ValueError("No hay plantacion asociada a esta tierra")
        return self._finca
    
    def set_finca(self, finca: 'Plantacion') -> None:
        """Asocia una plantacion a esta tierra."""
        self._finca = finca
    
    def __str__(self) -> str:
        finca_info = "sin plantacion" if self._finca is None else f"con plantacion: {self._finca.get_nombre()}"
        return (f"Tierra(padron={self._id_padron_catastral}, "
                f"superficie={self._superficie}m², "
                f"domicilio='{self._domicilio}', "
                f"{finca_info})")
    
    def __repr__(self) -> str:
        return self.__str__()