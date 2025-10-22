"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\factory
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\factory\__init__.py
# ================================================================================

"""Patrones Factory para creacion de objetos."""

from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory

__all__ = ['CultivoFactory']

# ================================================================================
# ARCHIVO 2/2: cultivo_factory.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\factory\cultivo_factory.py
# ================================================================================

from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.entidades.cultivos.tipos_aceituna import TipoAceituna

class CultivoFactory:
    """Factory Method para crear cultivos."""
    
    _ultimo_id = 0  # Contador para IDs unicos
    
    @classmethod
    def _obtener_nuevo_id(cls) -> int:
        """Genera un nuevo ID unico para cultivos."""
        cls._ultimo_id += 1
        return cls._ultimo_id
    
    @staticmethod
    def crear_cultivo(especie: str) -> Cultivo:
        """
        Crea un cultivo del tipo especificado.
        
        Args:
            especie: Tipo de cultivo ("Pino", "Olivo", "Lechuga", "Zanahoria")
            
        Returns:
            Cultivo: Instancia del cultivo creado
            
        Raises:
            ValueError: Si la especie es desconocida
        """
        factories = {
            "Pino": CultivoFactory._crear_pino,
            "Olivo": CultivoFactory._crear_olivo, 
            "Lechuga": CultivoFactory._crear_lechuga,
            "Zanahoria": CultivoFactory._crear_zanahoria
        }
        
        if especie not in factories:
            raise ValueError(f"Especie desconocida: {especie}")
        
        return factories[especie]()
    
    @staticmethod
    def _crear_pino() -> Pino:
        """Crea un pino con variedad por defecto."""
        from python_forestacion.entidades.cultivos.pino import Pino
        id = CultivoFactory._obtener_nuevo_id()
        return Pino(id=id, variedad="Parana")
    
    @staticmethod
    def _crear_olivo() -> Olivo:
        """Crea un olivo con tipo de aceituna por defecto."""
        from python_forestacion.entidades.cultivos.olivo import Olivo
        id = CultivoFactory._obtener_nuevo_id()
        return Olivo(id=id, tipo_aceituna=TipoAceituna.ARBEQUINA)
    
    @staticmethod
    def _crear_lechuga() -> Lechuga:
        """Crea una lechuga con variedad por defecto."""
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        id = CultivoFactory._obtener_nuevo_id()
        return Lechuga(id=id, variedad="Crespa")
    
    @staticmethod
    def _crear_zanahoria() -> Zanahoria:
        """Crea una zanahoria (regular por defecto)."""
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
        id = CultivoFactory._obtener_nuevo_id()
        return Zanahoria(id=id, baby_carrot=False)

