from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion

class RegistroForestal:
    """Entidad RegistroForestal - documento oficial completo."""
    
    def __init__(
        self,
        id_padron: int,
        tierra: 'Tierra',
        plantacion: 'Plantacion', 
        propietario: str,
        avaluo: float
    ):
        self._id_padron = id_padron
        self._tierra = tierra
        self._plantacion = plantacion
        self._propietario = propietario
        self._avaluo = avaluo
    
    def get_id_padron(self) -> int:
        return self._id_padron
    
    def get_tierra(self) -> 'Tierra':
        return self._tierra
    
    def get_plantacion(self) -> 'Plantacion':
        return self._plantacion
    
    def get_propietario(self) -> str:
        return self._propietario
    
    def get_avaluo(self) -> float:
        return self._avaluo
    
    def set_propietario(self, propietario: str) -> None:
        if not propietario or not propietario.strip():
            raise ValueError("El propietario no puede estar vacio")
        self._propietario = propietario
    
    def set_avaluo(self, avaluo: float) -> None:
        if avaluo <= 0:
            raise ValueError("El avaluo debe ser un numero positivo")
        self._avaluo = avaluo
    
    def __str__(self) -> str:
        return (f"RegistroForestal(padron={self._id_padron}, "
                f"propietario='{self._propietario}', "
                f"avaluo=${self._avaluo:,.2f})")
    
    def __repr__(self) -> str:
        return self.__str__()