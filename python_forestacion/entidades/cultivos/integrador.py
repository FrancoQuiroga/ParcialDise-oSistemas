"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 9
"""

# ================================================================================
# ARCHIVO 1/9: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\__init__.py
# ================================================================================

"""Entidades para cultivos forestales y agricolas."""

from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.entidades.cultivos.tipos_aceituna import TipoAceituna

__all__ = [
    'Cultivo',
    'Arbol', 
    'Hortaliza',
    'Pino',
    'Olivo',
    'Lechuga',
    'Zanahoria',
    'TipoAceituna'
]

# ================================================================================
# ARCHIVO 2/9: arbol.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\arbol.py
# ================================================================================

from abc import ABC
from python_forestacion.entidades.cultivos.cultivo import Cultivo

class Arbol(Cultivo, ABC):
    """Clase base abstracta para todos los arboles."""
    
    def __init__(self, id: int, superficie: float, agua: int, altura: float):
        super().__init__(id, superficie, agua)
        self._altura = altura
    
    def get_altura(self) -> float:
        return self._altura
    
    def set_altura(self, altura: float) -> None:
        if altura < 0:
            raise ValueError("La altura no puede ser negativa")
        self._altura = altura

# ================================================================================
# ARCHIVO 3/9: cultivo.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\cultivo.py
# ================================================================================

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

class Cultivo(ABC):
    """Interfaz base para todos los cultivos del sistema."""
    
    def __init__(self, id: int, superficie: float, agua: int):
        self._id = id
        self._superficie = superficie
        self._agua = agua
    
    def get_id(self) -> int:
        return self._id
    
    def get_superficie(self) -> float:
        return self._superficie
    
    def get_agua(self) -> int:
        return self._agua
    
    def set_agua(self, agua: int) -> None:
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")
        self._agua = agua
    
    @abstractmethod
    def __str__(self) -> str:
        pass
    
    @abstractmethod
    def __repr__(self) -> str:
        pass

# ================================================================================
# ARCHIVO 4/9: hortaliza.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\hortaliza.py
# ================================================================================

from abc import ABC
from python_forestacion.entidades.cultivos.cultivo import Cultivo

class Hortaliza(Cultivo, ABC):
    """Clase base abstracta para todas las hortalizas."""
    
    def __init__(self, id: int, superficie: float, agua: int, invernadero: bool):
        super().__init__(id, superficie, agua)
        self._invernadero = invernadero
    
    def get_invernadero(self) -> bool:
        return self._invernadero
    
    def set_invernadero(self, invernadero: bool) -> None:
        self._invernadero = invernadero

# ================================================================================
# ARCHIVO 5/9: lechuga.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\lechuga.py
# ================================================================================

from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.constantes import (
    SUPERFICIE_LECHUGA,
    AGUA_INICIAL_LECHUGA
)

class Lechuga(Hortaliza):
    """Entidad Lechuga - hortaliza de hoja verde."""
    
    def __init__(self, id: int, variedad: str):
        super().__init__(
            id=id,
            superficie=SUPERFICIE_LECHUGA,
            agua=AGUA_INICIAL_LECHUGA,
            invernadero=True  # Siempre en invernadero segun US-006
        )
        self._variedad = variedad
    
    def get_variedad(self) -> str:
        return self._variedad
    
    def set_variedad(self, variedad: str) -> None:
        self._variedad = variedad
    
    def __str__(self) -> str:
        return (f"Lechuga(id={self._id}, variedad='{self._variedad}', "
                f"superficie={self._superficie}m², agua={self._agua}L, "
                f"invernadero={self._invernadero})")
    
    def __repr__(self) -> str:
        return self.__str__()

# ================================================================================
# ARCHIVO 6/9: olivo.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\olivo.py
# ================================================================================

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.tipos_aceituna import TipoAceituna
from python_forestacion.constantes import (
    SUPERFICIE_OLIVO,
    AGUA_INICIAL_OLIVO,
    ALTURA_INICIAL_ARBOL
)

class Olivo(Arbol):
    """Entidad Olivo - arbol olivicola."""
    
    def __init__(self, id: int, tipo_aceituna: TipoAceituna = TipoAceituna.ARBEQUINA):
        super().__init__(
            id=id,
            superficie=SUPERFICIE_OLIVO,
            agua=AGUA_INICIAL_OLIVO,
            altura=ALTURA_INICIAL_ARBOL
        )
        self._tipo_aceituna = tipo_aceituna
    
    def get_tipo_aceituna(self) -> TipoAceituna:
        return self._tipo_aceituna
    
    def set_tipo_aceituna(self, tipo_aceituna: TipoAceituna) -> None:
        self._tipo_aceituna = tipo_aceituna
    
    def __str__(self) -> str:
        return (f"Olivo(id={self._id}, tipo_aceituna={self._tipo_aceituna}, "
                f"superficie={self._superficie}m², agua={self._agua}L, "
                f"altura={self._altura}m)")
    
    def __repr__(self) -> str:
        return self.__str__()

# ================================================================================
# ARCHIVO 7/9: pino.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\pino.py
# ================================================================================

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.constantes import (
    SUPERFICIE_PINO,
    AGUA_INICIAL_PINO, 
    ALTURA_INICIAL_ARBOL
)

class Pino(Arbol):
    """Entidad Pino - arbol forestal maderable."""
    
    def __init__(self, id: int, variedad: str):
        super().__init__(
            id=id,
            superficie=SUPERFICIE_PINO,
            agua=AGUA_INICIAL_PINO,
            altura=ALTURA_INICIAL_ARBOL
        )
        self._variedad = variedad
    
    def get_variedad(self) -> str:
        return self._variedad
    
    def set_variedad(self, variedad: str) -> None:
        self._variedad = variedad
    
    def __str__(self) -> str:
        return (f"Pino(id={self._id}, variedad='{self._variedad}', "
                f"superficie={self._superficie}m², agua={self._agua}L, "
                f"altura={self._altura}m)")
    
    def __repr__(self) -> str:
        return self.__str__()

# ================================================================================
# ARCHIVO 8/9: tipos_aceituna.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\tipos_aceituna.py
# ================================================================================

from enum import Enum

class TipoAceituna(Enum):
    """Enum para los tipos de aceituna de los olivos."""
    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"
    
    def __str__(self) -> str:
        return self.value

# ================================================================================
# ARCHIVO 9/9: zanahoria.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\zanahoria.py
# ================================================================================

from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.constantes import (
    SUPERFICIE_ZANAHORIA,
    AGUA_INICIAL_ZANAHORIA
)

class Zanahoria(Hortaliza):
    """Entidad Zanahoria - hortaliza de raiz."""
    
    def __init__(self, id: int, baby_carrot: bool = False):
        super().__init__(
            id=id,
            superficie=SUPERFICIE_ZANAHORIA,
            agua=AGUA_INICIAL_ZANAHORIA,
            invernadero=False  # Siempre a campo abierto segun US-007
        )
        self._baby_carrot = baby_carrot
    
    def is_baby_carrot(self) -> bool:
        return self._baby_carrot
    
    def set_baby_carrot(self, baby_carrot: bool) -> None:
        self._baby_carrot = baby_carrot
    
    def __str__(self) -> str:
        tipo = "Baby carrot" if self._baby_carrot else "Regular"
        return (f"Zanahoria(id={self._id}, tipo='{tipo}', "
                f"superficie={self._superficie}m², agua={self._agua}L, "
                f"invernadero={self._invernadero})")
    
    def __repr__(self) -> str:
        return self.__str__()

