"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\impl
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\impl\__init__.py
# ================================================================================

"""Implementaciones de estrategias."""

from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy

__all__ = [
    'AbsorcionSeasonalStrategy',
    'AbsorcionConstanteStrategy'
]

# ================================================================================
# ARCHIVO 2/3: absorcion_constante_strategy.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\impl\absorcion_constante_strategy.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/3: absorcion_seasonal_strategy.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\impl\absorcion_seasonal_strategy.py
# ================================================================================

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

