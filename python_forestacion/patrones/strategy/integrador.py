"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\__init__.py
# ================================================================================

"""Patrones Strategy para algoritmos intercambiables."""

from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy

__all__ = ['AbsorcionAguaStrategy']

# ================================================================================
# ARCHIVO 2/2: absorcion_agua_strategy.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\absorcion_agua_strategy.py
# ================================================================================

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

