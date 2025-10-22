from datetime import date
from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy
from python_forestacion.constantes import (
    MES_INICIO_VERANO,
    MES_FIN_VERANO,
    ABSORCION_SEASONAL_VERANO,
    ABSORCION_SEASONAL_INVIERNO
)

class AbsorcionSeasonalStrategy(AbsorcionAguaStrategy):
    """Estrategia estacional para arboles (Pino, Olivo)."""
    
    def calcular_absorcion(
        self,
        cultivo,
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> int:
        """
        Calcula absorcion estacional: 5L en verano, 2L en invierno.
        
        Args:
            cultivo: Cultivo que absorbe agua
            fecha: Fecha para determinar estacion
            temperatura: Temperatura actual (no usada en esta estrategia)
            humedad: Humedad actual (no usada en esta estrategia)
            
        Returns:
            int: 5L en verano, 2L en invierno
        """
        mes = fecha.month
        
        # Verano: marzo (3) a agosto (8)
        if MES_INICIO_VERANO <= mes <= MES_FIN_VERANO:
            return ABSORCION_SEASONAL_VERANO
        else:
            return ABSORCION_SEASONAL_INVIERNO