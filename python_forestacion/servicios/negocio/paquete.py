from typing import Generic, TypeVar, List, Type
from python_forestacion.entidades.cultivos.cultivo import Cultivo

T = TypeVar('T', bound=Cultivo)

class Paquete(Generic[T]):
    """Paquete generico tipo-seguro para cultivos cosechados."""
    
    def __init__(
        self,
        id_paquete: int,
        tipo_cultivo: Type[T],
        cultivos: List[T]
    ):
        self._id_paquete = id_paquete
        self._tipo_cultivo = tipo_cultivo
        self._cultivos = cultivos
    
    def get_id_paquete(self) -> int:
        return self._id_paquete
    
    def get_tipo_cultivo(self) -> Type[T]:
        return self._tipo_cultivo
    
    def get_cultivos(self) -> List[T]:
        return self._cultivos.copy()  # Defensive copy
    
    def get_cantidad(self) -> int:
        return len(self._cultivos)
    
    def mostrar_contenido_caja(self) -> None:
        """Muestra el contenido del paquete en formato legible."""
        print(f"\nContenido de la caja:")
        print(f"  Tipo: {self._tipo_cultivo.__name__}")
        print(f"  Cantidad: {self.get_cantidad()}")
        print(f"  ID Paquete: {self._id_paquete}")
        
        if self._cultivos:
            print(f"  Detalle:")
            for i, cultivo in enumerate(self._cultivos[:5], 1):  # Mostrar primeros 5
                print(f"    {i}. {cultivo}")
            if len(self._cultivos) > 5:
                print(f"    ... y {len(self._cultivos) - 5} más")
        else:
            print(f"  ⚠️  Caja vacía")
    
    def __str__(self) -> str:
        return f"Paquete(id={self._id_paquete}, tipo={self._tipo_cultivo.__name__}, cantidad={len(self._cultivos)})"
    
    def __repr__(self) -> str:
        return self.__str__()