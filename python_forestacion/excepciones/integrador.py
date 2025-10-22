"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 6
"""

# ================================================================================
# ARCHIVO 1/6: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\__init__.py
# ================================================================================

"""Excepciones personalizadas del sistema."""

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.persistencia_exception import PersistenciaException
from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException

__all__ = [
    'ForestacionException',
    'PersistenciaException', 
    'SuperficieInsuficienteException',
    'AguaAgotadaException'
]

# ================================================================================
# ARCHIVO 2/6: agua_agotada_exception.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\agua_agotada_exception.py
# ================================================================================

from python_forestacion.excepciones.forestacion_exception import ForestacionException

class AguaAgotadaException(ForestacionException):
    """Excepcion para cuando no hay agua suficiente para riego."""
    
    def __init__(
        self, 
        user_message: str, 
        technical_message: str,
        agua_disponible: float,
        agua_requerida: float,
        contexto: str = None
    ):
        super().__init__(user_message, technical_message, contexto)
        self._agua_disponible = agua_disponible
        self._agua_requerida = agua_requerida
    
    def get_agua_disponible(self) -> float:
        return self._agua_disponible
    
    def get_agua_requerida(self) -> float:
        return self._agua_requerida
    
    def get_full_message(self) -> str:
        base = super().get_full_message()
        return f"{base} | Disponible: {self._agua_disponible}L | Requerida: {self._agua_requerida}L"

# ================================================================================
# ARCHIVO 3/6: forestacion_exception.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\forestacion_exception.py
# ================================================================================

from abc import ABC
from typing import Optional

from abc import ABC
from typing import Optional

class ForestacionException(Exception, ABC):
    """Excepcion base para todas las excepciones del sistema forestal."""
    
    def __init__(
        self, 
        user_message: str, 
        technical_message: str, 
        contexto: Optional[str] = None
    ):
        self._user_message = user_message
        self._technical_message = technical_message
        self._contexto = contexto
        super().__init__(self._user_message)
    
    def get_user_message(self) -> str:
        return self._user_message
    
    def get_technical_message(self) -> str:
        return self._technical_message
    
    def get_contexto(self) -> Optional[str]:
        return self._contexto
    
    def get_full_message(self) -> str:
        base = f"Error: {self._user_message}"
        if self._contexto:
            base += f" | Contexto: {self._contexto}"
        return base

# ================================================================================
# ARCHIVO 4/6: mensajes_exception.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\mensajes_exception.py
# ================================================================================



# ================================================================================
# ARCHIVO 5/6: persistencia_exception.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\persistencia_exception.py
# ================================================================================

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from typing import Optional

class PersistenciaException(ForestacionException):
    """Excepcion para errores de persistencia."""
    
    def __init__(
        self, 
        user_message: str, 
        technical_message: str,
        nombre_archivo: str,
        tipo_operacion: str,
        contexto: Optional[str] = None
    ):
        super().__init__(user_message, technical_message, contexto)
        self._nombre_archivo = nombre_archivo
        self._tipo_operacion = tipo_operacion
    
    def get_nombre_archivo(self) -> str:
        return self._nombre_archivo
    
    def get_tipo_operacion(self) -> str:
        return self._tipo_operacion
    
    def get_full_message(self) -> str:
        base = super().get_full_message()
        return f"{base} | Archivo: {self._nombre_archivo} | Operacion: {self._tipo_operacion}"

# ================================================================================
# ARCHIVO 6/6: superficie_insuficiente_exception.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\superficie_insuficiente_exception.py
# ================================================================================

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

