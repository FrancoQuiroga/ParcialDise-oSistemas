"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\terrenos
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\terrenos\__init__.py
# ================================================================================

"""Entidades para gestion de terrenos y plantaciones."""

# ================================================================================
# ARCHIVO 2/4: plantacion.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\terrenos\plantacion.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/4: registro_forestal.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\terrenos\registro_forestal.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/4: tierra.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\terrenos\tierra.py
# ================================================================================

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

