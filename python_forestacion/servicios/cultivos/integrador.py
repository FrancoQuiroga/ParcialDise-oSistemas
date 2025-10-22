"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 8
"""

# ================================================================================
# ARCHIVO 1/8: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/8: arbol_service.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\arbol_service.py
# ================================================================================

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy

class ArbolService(CultivoService):
    """Servicio base para arboles (Pino, Olivo)."""
    
    def __init__(self, estrategia_absorcion: AbsorcionAguaStrategy):
        super().__init__(estrategia_absorcion)
    
    def _mostrar_datos_arbol(self, cultivo) -> None:
        """Muestra datos especificos de arboles."""
        self._mostrar_datos_base(cultivo)
        print(f"ID: {cultivo.get_id()}")
        print(f"Altura: {cultivo.get_altura()} m")

# ================================================================================
# ARCHIVO 3/8: cultivo_service.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\cultivo_service.py
# ================================================================================

from abc import ABC, abstractmethod
from datetime import date
from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy

class CultivoService(ABC):
    """Servicio base abstracto para todos los servicios de cultivos."""
    
    def __init__(self, estrategia_absorcion: AbsorcionAguaStrategy):
        self._estrategia_absorcion = estrategia_absorcion
    
    def absorver_agua(
        self,
        cultivo,
        fecha: date = None,
        temperatura: float = 20.0,
        humedad: float = 50.0
    ) -> int:
        """
        Hace que un cultivo absorba agua usando la estrategia configurada.
        
        Args:
            cultivo: Cultivo que absorbe agua
            fecha: Fecha actual (por defecto hoy)
            temperatura: Temperatura ambiental
            humedad: Humedad ambiental
            
        Returns:
            int: Cantidad de agua absorbida
        """
        if fecha is None:
            fecha = date.today()
        
        agua_absorvida = self._estrategia_absorcion.calcular_absorcion(
            cultivo, fecha, temperatura, humedad
        )
        
        # Actualizar agua del cultivo
        agua_actual = cultivo.get_agua()
        cultivo.set_agua(agua_actual + agua_absorvida)
        
        return agua_absorvida
    
    @abstractmethod
    def mostrar_datos(self, cultivo) -> None:
        """Muestra los datos especificos del tipo de cultivo."""
        pass
    
    def _mostrar_datos_base(self, cultivo) -> None:
        """Muestra los datos base comunes a todos los cultivos."""
        print(f"Cultivo: {cultivo.__class__.__name__}")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")

# ================================================================================
# ARCHIVO 4/8: cultivo_service_registry.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\cultivo_service_registry.py
# ================================================================================

from threading import Lock
from typing import Dict, Type, Callable
from datetime import date

# Importaciones necesarias para los handlers
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

class CultivoServiceRegistry:
    """
    Registry central para servicios de cultivos - Implementa Singleton pattern.
    Elimina cascadas de isinstance() mediante dispatch polimorfico.
    """
    
    _instance = None
    _lock = Lock()
    
    def __new__(cls):
        """Implementacion Singleton con double-checked locking thread-safe."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._inicializar_servicios()
        return cls._instance
    
    @classmethod
    def get_instance(cls):
        """Metodo de clase para obtener la instancia singleton."""
        if cls._instance is None:
            cls()
        return cls._instance
    
    def _inicializar_servicios(self):
        """Inicializa todos los servicios y handlers del registry."""
        # Importar servicios aquí para evitar imports circulares
        from python_forestacion.servicios.cultivos.pino_service import PinoService
        from python_forestacion.servicios.cultivos.olivo_service import OlivoService
        from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
        from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService
        
        # Inicializar servicios
        self._pino_service = PinoService()
        self._olivo_service = OlivoService()
        self._lechuga_service = LechugaService()
        self._zanahoria_service = ZanahoriaService()
        
        # Diccionarios de handlers para dispatch polimorfico
        self._absorber_agua_handlers: Dict[Type[Cultivo], Callable] = {
            Pino: self._absorber_agua_pino,
            Olivo: self._absorber_agua_olivo,
            Lechuga: self._absorber_agua_lechuga,
            Zanahoria: self._absorber_agua_zanahoria
        }
        
        self._mostrar_datos_handlers: Dict[Type[Cultivo], Callable] = {
            Pino: self._mostrar_datos_pino,
            Olivo: self._mostrar_datos_olivo,
            Lechuga: self._mostrar_datos_lechuga,
            Zanahoria: self._mostrar_datos_zanahoria
        }
        
        self._hacer_crecer_handlers: Dict[Type[Cultivo], Callable] = {
            Pino: self._hacer_crecer_pino,
            Olivo: self._hacer_crecer_olivo,
            # Lechuga y Zanahoria no crecen en altura
        }
    
    # === METODOS PUBLICOS ===
    
    def absorber_agua(self, cultivo: Cultivo, fecha: date = None, temperatura: float = 20.0, humedad: float = 50.0) -> int:
        """
        Despacho polimorfico para absorber agua segun tipo de cultivo.
        
        Args:
            cultivo: Cultivo a regar
            fecha: Fecha para calculos estacionales
            temperatura: Temperatura ambiental
            humedad: Humedad ambiental
            
        Returns:
            int: Cantidad de agua absorbida
            
        Raises:
            ValueError: Si el tipo de cultivo no esta registrado
        """
        tipo = type(cultivo)
        if tipo not in self._absorber_agua_handlers:
            raise ValueError(f"Tipo de cultivo desconocido: {tipo}")
        
        return self._absorber_agua_handlers[tipo](cultivo, fecha, temperatura, humedad)
    
    def mostrar_datos(self, cultivo: Cultivo) -> None:
        """
        Despacho polimorfico para mostrar datos especificos del cultivo.
        
        Args:
            cultivo: Cultivo a mostrar
            
        Raises:
            ValueError: Si el tipo de cultivo no esta registrado
        """
        tipo = type(cultivo)
        if tipo not in self._mostrar_datos_handlers:
            raise ValueError(f"Tipo de cultivo desconocido: {tipo}")
        
        self._mostrar_datos_handlers[tipo](cultivo)
    
    def hacer_crecer(self, cultivo: Cultivo) -> None:
        """
        Despacho polimorfico para hacer crecer cultivos (solo arboles).
        
        Args:
            cultivo: Cultivo a hacer crecer
        """
        tipo = type(cultivo)
        if tipo in self._hacer_crecer_handlers:
            self._hacer_crecer_handlers[tipo](cultivo)
    
    # === HANDLERS PARA PINO ===
    
    def _absorber_agua_pino(self, cultivo: Pino, fecha: date, temperatura: float, humedad: float) -> int:
        """Handler especifico para absorber agua de Pino."""
        return self._pino_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _mostrar_datos_pino(self, cultivo: Pino) -> None:
        """Handler especifico para mostrar datos de Pino."""
        self._pino_service.mostrar_datos(cultivo)
    
    def _hacer_crecer_pino(self, cultivo: Pino) -> None:
        """Handler especifico para hacer crecer Pino."""
        self._pino_service.hacer_crecer(cultivo)
    
    # === HANDLERS PARA OLIVO ===
    
    def _absorber_agua_olivo(self, cultivo: Olivo, fecha: date, temperatura: float, humedad: float) -> int:
        """Handler especifico para absorber agua de Olivo."""
        return self._olivo_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _mostrar_datos_olivo(self, cultivo: Olivo) -> None:
        """Handler especifico para mostrar datos de Olivo."""
        self._olivo_service.mostrar_datos(cultivo)
    
    def _hacer_crecer_olivo(self, cultivo: Olivo) -> None:
        """Handler especifico para hacer crecer Olivo."""
        self._olivo_service.hacer_crecer(cultivo)
    
    # === HANDLERS PARA LECHUGA ===
    
    def _absorber_agua_lechuga(self, cultivo: Lechuga, fecha: date, temperatura: float, humedad: float) -> int:
        """Handler especifico para absorber agua de Lechuga."""
        return self._lechuga_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _mostrar_datos_lechuga(self, cultivo: Lechuga) -> None:
        """Handler especifico para mostrar datos de Lechuga."""
        self._lechuga_service.mostrar_datos(cultivo)
    
    # === HANDLERS PARA ZANAHORIA ===
    
    def _absorber_agua_zanahoria(self, cultivo: Zanahoria, fecha: date, temperatura: float, humedad: float) -> int:
        """Handler especifico para absorber agua de Zanahoria."""
        return self._zanahoria_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _mostrar_datos_zanahoria(self, cultivo: Zanahoria) -> None:
        """Handler especifico para mostrar datos de Zanahoria."""
        self._zanahoria_service.mostrar_datos(cultivo)
    
    # === METODOS DE VERIFICACION ===
    
    def verificar_singleton(self) -> bool:
        """Verifica que el Singleton este funcionando correctamente."""
        instancia1 = CultivoServiceRegistry()
        instancia2 = CultivoServiceRegistry()
        instancia3 = CultivoServiceRegistry.get_instance()
        
        return (instancia1 is instancia2 and 
                instancia2 is instancia3 and 
                instancia1 is instancia3)
    
    def get_cantidad_handlers(self) -> dict:
        """Obtiene estadisticas de handlers registrados."""
        return {
            "absorber_agua": len(self._absorber_agua_handlers),
            "mostrar_datos": len(self._mostrar_datos_handlers),
            "hacer_crecer": len(self._hacer_crecer_handlers),
            "tipos_registrados": list(self._absorber_agua_handlers.keys())
        }
    
    def __str__(self) -> str:
        return f"CultivoServiceRegistry(handlers={self.get_cantidad_handlers()})"
    
    def __repr__(self) -> str:
        return self.__str__()

# ================================================================================
# ARCHIVO 5/8: lechuga_service.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\lechuga_service.py
# ================================================================================

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.constantes import ABSORCION_CONSTANTE_LECHUGA

class LechugaService(CultivoService):
    """Servicio para operaciones especificas de Lechuga."""
    
    def __init__(self):
        # Lechuga usa estrategia constante de 1L
        super().__init__(AbsorcionConstanteStrategy(ABSORCION_CONSTANTE_LECHUGA))
    
    def mostrar_datos(self, cultivo: Lechuga) -> None:
        """Muestra datos especificos de la Lechuga."""
        self._mostrar_datos_base(cultivo)
        print(f"Variedad: {cultivo.get_variedad()}")
        print(f"Invernadero: {'Si' if cultivo.get_invernadero() else 'No'}")

# ================================================================================
# ARCHIVO 6/8: olivo_service.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\olivo_service.py
# ================================================================================

from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.entidades.cultivos.olivo import Olivo

class OlivoService(ArbolService):
    """Servicio para operaciones especificas de Olivo."""
    
    def __init__(self):
        # Olivo usa estrategia estacional
        super().__init__(AbsorcionSeasonalStrategy())
    
    def mostrar_datos(self, cultivo: Olivo) -> None:
        """Muestra datos especificos del Olivo."""
        self._mostrar_datos_arbol(cultivo)
        print(f"Tipo de aceituna: {cultivo.get_tipo_aceituna()}")
    
    def hacer_crecer(self, cultivo: Olivo) -> None:
        """Hace crecer el olivo en altura."""
        altura_actual = cultivo.get_altura()
        # Olivo crece 0.01m por riego segun US-008
        cultivo.set_altura(altura_actual + 0.01)

# ================================================================================
# ARCHIVO 7/8: pino_service.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\pino_service.py
# ================================================================================

from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.entidades.cultivos.pino import Pino

class PinoService(ArbolService):
    """Servicio para operaciones especificas de Pino."""
    
    def __init__(self):
        # Pino usa estrategia estacional
        super().__init__(AbsorcionSeasonalStrategy())
    
    def mostrar_datos(self, cultivo: Pino) -> None:
        """Muestra datos especificos del Pino."""
        self._mostrar_datos_arbol(cultivo)
        print(f"Variedad: {cultivo.get_variedad()}")
    
    def hacer_crecer(self, cultivo: Pino) -> None:
        """Hace crecer el pino en altura."""
        altura_actual = cultivo.get_altura()
        # Pino crece 0.10m por riego segun US-008
        cultivo.set_altura(altura_actual + 0.10)

# ================================================================================
# ARCHIVO 8/8: zanahoria_service.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\zanahoria_service.py
# ================================================================================

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.constantes import ABSORCION_CONSTANTE_ZANAHORIA

class ZanahoriaService(CultivoService):
    """Servicio para operaciones especificas de Zanahoria."""
    
    def __init__(self):
        # Zanahoria usa estrategia constante de 2L
        super().__init__(AbsorcionConstanteStrategy(ABSORCION_CONSTANTE_ZANAHORIA))
    
    def mostrar_datos(self, cultivo: Zanahoria) -> None:
        """Muestra datos especificos de la Zanahoria."""
        self._mostrar_datos_base(cultivo)
        tipo = "Baby carrot" if cultivo.is_baby_carrot() else "Regular"
        print(f"Tipo: {tipo}")

