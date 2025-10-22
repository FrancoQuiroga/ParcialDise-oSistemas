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