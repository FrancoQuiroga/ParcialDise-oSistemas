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