from datetime import date
from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy

class AbsorcionConstanteStrategy(AbsorcionAguaStrategy):
    """Estrategia constante para hortalizas (Lechuga, Zanahoria)."""
    
    def __init__(self, cantidad_constante: int):
        """
        Args:
            cantidad_constante: Cantidad fija de agua a absorber
        """
        self._cantidad_constante = cantidad_constante
    
    def calcular_absorcion(
        self,
        cultivo,
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> int:
        """
        Calcula absorcion constante independiente de estacion.
        
        Args:
            cultivo: Cultivo que absorbe agua
            fecha: Fecha actual (no usada)
            temperatura: Temperatura actual (no usada)
            humedad: Humedad actual (no usada)
            
        Returns:
            int: Cantidad constante configurada
        """
        return self._cantidad_constante