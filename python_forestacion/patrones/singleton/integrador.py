"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\singleton
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\singleton\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: cultivo_service_registry.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\singleton\cultivo_service_registry.py
# ================================================================================

from threading import Lock
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService

class CultivoServiceRegistry:
    """Singleton Registry para dispatch polimorfico de servicios de cultivos."""
    
    _instance = None
    _lock = Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._inicializar_servicios()
        return cls._instance
    
    @classmethod
    def get_instance(cls):
        """Obtiene la instancia singleton del registry."""
        if cls._instance is None:
            cls()
        return cls._instance
    
    def _inicializar_servicios(self):
        """Inicializa todos los servicios y registra los handlers."""
        # Inicializar servicios
        self._pino_service = PinoService()
        self._olivo_service = OlivoService()
        self._lechuga_service = LechugaService()
        self._zanahoria_service = ZanahoriaService()
        
        # Registrar handlers de absorcion de agua
        self._absorber_agua_handlers = {
            Pino: self._absorber_agua_pino,
            Olivo: self._absorber_agua_olivo,
            Lechuga: self._absorber_agua_lechuga,
            Zanahoria: self._absorber_agua_zanahoria
        }
        
        # Registrar handlers de mostrar datos
        self._mostrar_datos_handlers = {
            Pino: self._mostrar_datos_pino,
            Olivo: self._mostrar_datos_olivo,
            Lechuga: self._mostrar_datos_lechuga,
            Zanahoria: self._mostrar_datos_zanahoria
        }
        
        # Registrar handlers de crecimiento
        self._hacer_crecer_handlers = {
            Pino: self._hacer_crecer_pino,
            Olivo: self._hacer_crecer_olivo
            # Lechuga y Zanahoria no crecen en altura
        }
    
    # Handlers para absorcion de agua
    def _absorber_agua_pino(self, cultivo, fecha, temperatura, humedad):
        return self._pino_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _absorber_agua_olivo(self, cultivo, fecha, temperatura, humedad):
        return self._olivo_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _absorber_agua_lechuga(self, cultivo, fecha, temperatura, humedad):
        return self._lechuga_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _absorber_agua_zanahoria(self, cultivo, fecha, temperatura, humedad):
        return self._zanahoria_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    # Handlers para mostrar datos
    def _mostrar_datos_pino(self, cultivo):
        return self._pino_service.mostrar_datos(cultivo)
    
    def _mostrar_datos_olivo(self, cultivo):
        return self._olivo_service.mostrar_datos(cultivo)
    
    def _mostrar_datos_lechuga(self, cultivo):
        return self._lechuga_service.mostrar_datos(cultivo)
    
    def _mostrar_datos_zanahoria(self, cultivo):
        return self._zanahoria_service.mostrar_datos(cultivo)
    
    # Handlers para crecimiento
    def _hacer_crecer_pino(self, cultivo):
        return self._pino_service.hacer_crecer(cultivo)
    
    def _hacer_crecer_olivo(self, cultivo):
        return self._olivo_service.hacer_crecer(cultivo)
    
    # Métodos públicos
    def absorber_agua(self, cultivo, fecha=None, temperatura=20.0, humedad=50.0):
        """Hace que un cultivo absorba agua (dispatch polimorfico)."""
        tipo = type(cultivo)
        if tipo not in self._absorber_agua_handlers:
            raise ValueError(f"Tipo de cultivo no soportado: {tipo}")
        
        return self._absorber_agua_handlers[tipo](cultivo, fecha, temperatura, humedad)
    
    def mostrar_datos(self, cultivo):
        """Muestra los datos de un cultivo (dispatch polimorfico)."""
        tipo = type(cultivo)
        if tipo not in self._mostrar_datos_handlers:
            raise ValueError(f"Tipo de cultivo no soportado: {tipo}")
        
        return self._mostrar_datos_handlers[tipo](cultivo)
    
    def hacer_crecer(self, cultivo):
        """Hace crecer un cultivo en altura si corresponde."""
        tipo = type(cultivo)
        if tipo in self._hacer_crecer_handlers:
            return self._hacer_crecer_handlers[tipo](cultivo)
        # Si no tiene handler, no hace nada (hortalizas no crecen)

