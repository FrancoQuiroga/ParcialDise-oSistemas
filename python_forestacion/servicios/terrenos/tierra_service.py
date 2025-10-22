from typing import TYPE_CHECKING

# Importaciones directas (sin TYPE_CHECKING)
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.constantes import (
    PADRON_CATASTRAL_MINIMO,
    SUPERFICIE_MINIMA,
    AGUA_INICIAL_PLANTACION
)

if TYPE_CHECKING:
    # Solo para type checking, no para ejecucion
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion

class TierraService:
    """Servicio para operaciones relacionadas con Tierra."""
    
    def __init__(self):
        pass
    
    def crear_tierra(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str
    ) -> Tierra:  # Usar la clase real, no string
        """
        Crea una nueva tierra con validaciones.
        
        Args:
            id_padron_catastral: Numero entero positivo unico
            superficie: Superficie en metros cuadrados (mayor a 0)
            domicilio: Domicilio de ubicacion
            
        Returns:
            Tierra: Instancia de Tierra creada
            
        Raises:
            ValueError: Si los datos no son consistentes
        """
        self._validar_datos_tierra(id_padron_catastral, superficie, domicilio)
        
        tierra = Tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio
        )
        
        return tierra
    
    def crear_tierra_con_plantacion(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str,
        nombre_plantacion: str
    ) -> Tierra:  # Usar la clase real, no string
        """
        Crea una tierra con su plantacion asociada.
        
        Args:
            id_padron_catastral: Numero entero positivo unico
            superficie: Superficie en metros cuadrados
            domicilio: Domicilio de ubicacion
            nombre_plantacion: Nombre identificatorio de la plantacion
            
        Returns:
            Tierra: Instancia de Tierra con Plantacion asociada
        """
        # Crear tierra
        tierra = self.crear_tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio
        )
        
        # Crear plantacion
        plantacion = Plantacion(
            nombre=nombre_plantacion,
            superficie=superficie,  # Hereda superficie maxima
            agua=AGUA_INICIAL_PLANTACION
        )
        
        # Asociar tierra y plantacion
        tierra.set_finca(plantacion)
        
        return tierra
    
    def _validar_datos_tierra(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str
    ) -> None:
        """
        Valida los datos de entrada para crear una tierra.
        
        Args:
            id_padron_catastral: Numero de padron
            superficie: Superficie en m²
            domicilio: Domicilio de ubicacion
            
        Raises:
            ValueError: Si algun dato no es valido
        """
        # Validar padron catastral
        if not isinstance(id_padron_catastral, int):
            raise ValueError("El padron catastral debe ser un numero entero")
        
        if id_padron_catastral < PADRON_CATASTRAL_MINIMO:
            raise ValueError("El padron catastral debe ser un numero positivo")
        
        # Validar superficie
        if not isinstance(superficie, (int, float)):
            raise ValueError("La superficie debe ser un numero")
        
        if superficie <= SUPERFICIE_MINIMA:
            raise ValueError("superficie debe ser mayor a cero")
        
        # Validar domicilio
        if not isinstance(domicilio, str):
            raise ValueError("El domicilio debe ser una cadena de texto")
        
        if not domicilio.strip():
            raise ValueError("El domicilio no puede estar vacio")
    
    def modificar_tierra(
        self,
        tierra: Tierra,  # Usar la clase real, no string
        nueva_superficie: float = None,
        nuevo_domicilio: str = None
    ) -> Tierra:  # Usar la clase real, no string
        """
        Modifica una tierra existente.
        
        Args:
            tierra: Tierra a modificar
            nueva_superficie: Nueva superficie (opcional)
            nuevo_domicilio: Nuevo domicilio (opcional)
            
        Returns:
            Tierra: Tierra modificada
        """
        if nueva_superficie is not None:
            tierra.set_superficie(nueva_superficie)
        
        if nuevo_domicilio is not None:
            tierra.set_domicilio(nuevo_domicilio)
        
        return tierra