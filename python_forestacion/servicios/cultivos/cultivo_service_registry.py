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