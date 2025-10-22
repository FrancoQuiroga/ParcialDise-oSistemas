from abc import ABC, abstractmethod
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo

class AbsorcionAguaStrategy(ABC):
    """Interfaz Strategy para algoritmos de absorcion de agua."""
    
    @abstractmethod
    def calcular_absorcion(
        self,
        cultivo: 'Cultivo',
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> int:
        """
        Calcula la cantidad de agua que absorbe un cultivo.
        
        Args:
            cultivo: Cultivo que absorbe agua
            fecha: Fecha actual para calculos estacionales
            temperatura: Temperatura ambiental actual
            humedad: Humedad ambiental actual
            
        Returns:
            int: Cantidad de agua absorbida en litros
        """
        pass