from typing import Dict, Type, TypeVar, Generic, List, TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
    from python_forestacion.entidades.cultivos.cultivo import Cultivo

from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.servicios.negocio.paquete import Paquete

T = TypeVar('T', bound='Cultivo')

class FincasService:
    """Servicio para operaciones de negocio sobre multiples fincas."""
    
    def __init__(self):
        self._fincas: Dict[int, RegistroForestal] = {}  # ID padron -> Registro
        self._contador_paquetes = 0
    
    def add_finca(self, registro: RegistroForestal) -> None:
        """
        Agrega una finca al sistema.
        
        Args:
            registro: RegistroForestal a agregar
        """
        id_padron = registro.get_id_padron()
        
        if id_padron in self._fincas:
            raise ValueError(f"Ya existe una finca con padron {id_padron}")
        
        self._fincas[id_padron] = registro
        print(f"[FincasService] Finca agregada: {registro.get_propietario()} (Padron: {id_padron})")
    
    def buscar_finca(self, id_padron: int) -> RegistroForestal:
        """
        Busca una finca por ID de padron.
        
        Args:
            id_padron: ID del padron a buscar
            
        Returns:
            RegistroForestal: Finca encontrada
            
        Raises:
            ValueError: Si no se encuentra la finca
        """
        if id_padron not in self._fincas:
            raise ValueError(f"No se encontro finca con padron {id_padron}")
        
        return self._fincas[id_padron]
    
    def fumigar(self, id_padron: int, plaguicida: str) -> None:
        """
        Fumiga una plantacion completa con plaguicida especifico.
        
        Args:
            id_padron: ID de la finca a fumigar
            plaguicida: Tipo de plaguicida a aplicar
            
        Raises:
            ValueError: Si no se encuentra la finca
        """
        finca = self.buscar_finca(id_padron)
        plantacion = finca.get_plantacion()
        
        print(f"Fumigando plantacion '{plantacion.get_nombre()}' con: {plaguicida}")
        print(f"🌿 Fumigacion completada en {len(plantacion.get_cultivos())} cultivos")
    
    def cosechar_y_empaquetar(self, tipo_cultivo: Type[T]) -> Paquete[T]:
        """
        Cosecha todos los cultivos de un tipo especifico y los empaqueta.
        
        Args:
            tipo_cultivo: Tipo de cultivo a cosechar (Class)
            
        Returns:
            Paquete[T]: Paquete generico con los cultivos cosechados
        """
        cultivos_cosechados: List[T] = []
        
        print(f"COSECHANDO {tipo_cultivo.__name__} de todas las fincas...")
        
        for registro in self._fincas.values():
            plantacion = registro.get_plantacion()
            cultivos = plantacion.get_cultivos()
            
            # Filtrar cultivos del tipo especificado
            cultivos_tipo = [c for c in cultivos if isinstance(c, tipo_cultivo)]
            cultivos_cosechados.extend(cultivos_tipo)
            
            # Remover de la plantacion
            cultivos_restantes = [c for c in cultivos if not isinstance(c, tipo_cultivo)]
            # En una implementacion real, necesitariamos un metodo para reemplazar la lista
            
            if cultivos_tipo:
                print(f"  - {registro.get_propietario()}: {len(cultivos_tipo)} {tipo_cultivo.__name__}")
        
        # Crear paquete generico
        self._contador_paquetes += 1
        paquete = Paquete(
            id_paquete=self._contador_paquetes,
            tipo_cultivo=tipo_cultivo,
            cultivos=cultivos_cosechados
        )
        
        print(f"✅ Cosechados {len(cultivos_cosechados)} {tipo_cultivo.__name__} en total")
        
        return paquete
    
    def get_estadisticas(self) -> Dict:
        """Obtiene estadisticas del servicio de fincas."""
        return {
            "total_fincas": len(self._fincas),
            "fincas_por_propietario": {
                registro.get_propietario(): registro.get_id_padron()
                for registro in self._fincas.values()
            },
            "total_paquetes_generados": self._contador_paquetes
        }
    
    def __str__(self) -> str:
        return f"FincasService(fincas={len(self._fincas)}, paquetes={self._contador_paquetes})"