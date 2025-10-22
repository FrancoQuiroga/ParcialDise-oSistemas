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