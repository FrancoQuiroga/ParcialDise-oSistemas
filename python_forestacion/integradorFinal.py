"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion
Fecha de generacion: 2025-10-21 22:21:35
Total de archivos integrados: 67
Total de directorios procesados: 21
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: .
#   1. __init__.py
#   2. constantes.py
#
# DIRECTORIO: entidades
#   3. __init__.py
#
# DIRECTORIO: entidades\cultivos
#   4. __init__.py
#   5. arbol.py
#   6. cultivo.py
#   7. hortaliza.py
#   8. lechuga.py
#   9. olivo.py
#   10. pino.py
#   11. tipos_aceituna.py
#   12. zanahoria.py
#
# DIRECTORIO: entidades\personal
#   13. __init__.py
#   14. apto_medico.py
#   15. herramienta.py
#   16. tarea.py
#   17. trabajador.py
#
# DIRECTORIO: entidades\terrenos
#   18. __init__.py
#   19. plantacion.py
#   20. registro_forestal.py
#   21. tierra.py
#
# DIRECTORIO: excepciones
#   22. __init__.py
#   23. agua_agotada_exception.py
#   24. forestacion_exception.py
#   25. mensajes_exception.py
#   26. persistencia_exception.py
#   27. superficie_insuficiente_exception.py
#
# DIRECTORIO: patrones
#   28. __init__.py
#
# DIRECTORIO: patrones\factory
#   29. __init__.py
#   30. cultivo_factory.py
#
# DIRECTORIO: patrones\observer
#   31. __init__.py
#   32. observable.py
#   33. observer.py
#
# DIRECTORIO: patrones\observer\eventos
#   34. __init__.py
#   35. evento_plantación.py
#   36. evento_sensor.py
#
# DIRECTORIO: patrones\singleton
#   37. __init__.py
#   38. cultivo_service_registry.py
#
# DIRECTORIO: patrones\strategy
#   39. __init__.py
#   40. absorcion_agua_strategy.py
#
# DIRECTORIO: patrones\strategy\impl
#   41. __init__.py
#   42. absorcion_constante_strategy.py
#   43. absorcion_seasonal_strategy.py
#
# DIRECTORIO: riego
#   44. __init__.py
#
# DIRECTORIO: riego\control
#   45. __init__.py
#   46. control_riego_task.py
#
# DIRECTORIO: riego\sensores
#   47. __init__.py
#   48. humedad_reader_task.py
#   49. temperatura_reader_task.py
#
# DIRECTORIO: servicios
#   50. __init__.py
#
# DIRECTORIO: servicios\cultivos
#   51. __init__.py
#   52. arbol_service.py
#   53. cultivo_service.py
#   54. cultivo_service_registry.py
#   55. lechuga_service.py
#   56. olivo_service.py
#   57. pino_service.py
#   58. zanahoria_service.py
#
# DIRECTORIO: servicios\negocio
#   59. __init__.py
#   60. fincas_service.py
#   61. paquete.py
#
# DIRECTORIO: servicios\personal
#   62. __init__.py
#   63. trabajador_service.py
#
# DIRECTORIO: servicios\terrenos
#   64. __init__.py
#   65. plantacion_service.py
#   66. registro_forestal_service.py
#   67. tierra_service.py
#



################################################################################
# DIRECTORIO: .
################################################################################

# ==============================================================================
# ARCHIVO 1/67: __init__.py
# Directorio: .
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\__init__.py
# ==============================================================================

"""Sistema de Gestion Forestal - PythonForestal"""

# ==============================================================================
# ARCHIVO 2/67: constantes.py
# Directorio: .
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\constantes.py
# ==============================================================================

"""
Constantes centralizadas del sistema PythonForestal.
NO hardcodear valores magicos en el codigo.
"""

# ===== AGRICULTURA =====
SUPERFICIE_MINIMA = 0.0
PADRON_CATASTRAL_MINIMO = 1

# ===== AGUA =====
AGUA_MINIMA_RIEGO = 10
AGUA_INICIAL_PLANTACION = 500

# ===== CULTIVOS - SUPERFICIES =====
SUPERFICIE_PINO = 2.0
SUPERFICIE_OLIVO = 3.0
SUPERFICIE_LECHUGA = 0.10
SUPERFICIE_ZANAHORIA = 0.15

# ===== CULTIVOS - AGUA INICIAL =====
AGUA_INICIAL_PINO = 2
AGUA_INICIAL_OLIVO = 5
AGUA_INICIAL_LECHUGA = 1
AGUA_INICIAL_ZANAHORIA = 0

# ===== CULTIVOS - ALTURA =====
ALTURA_INICIAL_ARBOL = 1.0

# ===== ESTRATEGIAS DE ABSORCION =====
# Estacional (Arboles)
MES_INICIO_VERANO = 3  # Marzo
MES_FIN_VERANO = 8     # Agosto
ABSORCION_SEASONAL_VERANO = 5  # Litros en verano
ABSORCION_SEASONAL_INVIERNO = 2  # Litros en invierno

# Constante (Hortalizas)
ABSORCION_CONSTANTE_LECHUGA = 1  # Litros siempre
ABSORCION_CONSTANTE_ZANAHORIA = 2  # Litros siempre

# ===== RIEGO AUTOMATIZADO =====
# Sensores
INTERVALO_SENSOR_TEMPERATURA = 2.0  # segundos
INTERVALO_SENSOR_HUMEDAD = 3.0      # segundos
INTERVALO_CONTROL_RIEGO = 2.5       # segundos

# Rangos de sensores
SENSOR_TEMP_MIN = -25  # °C
SENSOR_TEMP_MAX = 50   # °C
SENSOR_HUMEDAD_MIN = 0    # %
SENSOR_HUMEDAD_MAX = 100  # %

# Condiciones de riego
TEMP_MIN_RIEGO = 8    # °C
TEMP_MAX_RIEGO = 15   # °C
HUMEDAD_MAX_RIEGO = 50  # %

# ===== THREADING =====
THREAD_JOIN_TIMEOUT = 2.0  # segundos

# ===== PERSISTENCIA =====
DIRECTORIO_DATA = "data"
EXTENSION_DATA = ".dat"


################################################################################
# DIRECTORIO: entidades
################################################################################

# ==============================================================================
# ARCHIVO 3/67: __init__.py
# Directorio: entidades
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\__init__.py
# ==============================================================================

"""Entidades del dominio forestal."""


################################################################################
# DIRECTORIO: entidades\cultivos
################################################################################

# ==============================================================================
# ARCHIVO 4/67: __init__.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\__init__.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 5/67: arbol.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\arbol.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 6/67: cultivo.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\cultivo.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 7/67: hortaliza.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\hortaliza.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 8/67: lechuga.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\lechuga.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 9/67: olivo.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\olivo.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 10/67: pino.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\pino.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 11/67: tipos_aceituna.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\tipos_aceituna.py
# ==============================================================================

from enum import Enum

class TipoAceituna(Enum):
    """Enum para los tipos de aceituna de los olivos."""
    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"
    
    def __str__(self) -> str:
        return self.value

# ==============================================================================
# ARCHIVO 12/67: zanahoria.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\cultivos\zanahoria.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: entidades\personal
################################################################################

# ==============================================================================
# ARCHIVO 13/67: __init__.py
# Directorio: entidades\personal
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal\__init__.py
# ==============================================================================

"""Entidades para gestion de personal."""

from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.herramienta import Herramienta

__all__ = [
    'Trabajador',
    'Tarea', 
    'AptoMedico',
    'Herramienta'
]

# ==============================================================================
# ARCHIVO 14/67: apto_medico.py
# Directorio: entidades\personal
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal\apto_medico.py
# ==============================================================================

from datetime import date
from typing import Optional

class AptoMedico:
    """Entidad AptoMedico - certificacion medica de un trabajador."""
    
    def __init__(
        self,
        apto: bool,
        fecha_emision: date,
        observaciones: Optional[str] = None
    ):
        self._apto = apto
        self._fecha_emision = fecha_emision
        self._observaciones = observaciones
    
    def esta_apto(self) -> bool:
        return self._apto
    
    def set_apto(self, apto: bool) -> None:
        self._apto = apto
    
    def get_fecha_emision(self) -> date:
        return self._fecha_emision
    
    def set_fecha_emision(self, fecha: date) -> None:
        self._fecha_emision = fecha
    
    def get_observaciones(self) -> Optional[str]:
        return self._observaciones
    
    def set_observaciones(self, observaciones: str) -> None:
        self._observaciones = observaciones
    
    def __str__(self) -> str:
        estado = "APTO" if self._apto else "NO APTO"
        obs = f", observaciones='{self._observaciones}'" if self._observaciones else ""
        return f"AptoMedico(estado={estado}, fecha={self._fecha_emision}{obs})"
    
    def __repr__(self) -> str:
        return self.__str__()

# ==============================================================================
# ARCHIVO 15/67: herramienta.py
# Directorio: entidades\personal
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal\herramienta.py
# ==============================================================================

class Herramienta:
    """Entidad Herramienta - instrumento de trabajo agricola."""
    
    def __init__(
        self,
        id_herramienta: int,
        nombre: str,
        certificado_hys: bool = False
    ):
        self._id_herramienta = id_herramienta
        self._nombre = nombre
        self._certificado_hys = certificado_hys
    
    def get_id_herramienta(self) -> int:
        return self._id_herramienta
    
    def get_nombre(self) -> str:
        return self._nombre
    
    def set_nombre(self, nombre: str) -> None:
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
        self._nombre = nombre
    
    def tiene_certificado_hys(self) -> bool:
        return self._certificado_hys
    
    def set_certificado_hys(self, certificado: bool) -> None:
        self._certificado_hys = certificado
    
    def __str__(self) -> str:
        cert = "certificada" if self._certificado_hys else "no certificada"
        return f"Herramienta(id={self._id_herramienta}, nombre='{self._nombre}', {cert})"
    
    def __repr__(self) -> str:
        return self.__str__()

# ==============================================================================
# ARCHIVO 16/67: tarea.py
# Directorio: entidades\personal
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal\tarea.py
# ==============================================================================

from datetime import date
from typing import TYPE_CHECKING

class Tarea:
    """Entidad Tarea - trabajo asignado a un trabajador."""
    
    def __init__(
        self,
        id: int,
        fecha_programada: date,
        descripcion: str,
        estado: str = "pendiente"
    ):
        self._id = id
        self._fecha_programada = fecha_programada
        self._descripcion = descripcion
        self._estado = estado
    
    def get_id(self) -> int:
        return self._id
    
    def get_fecha_programada(self) -> date:
        return self._fecha_programada
    
    def set_fecha_programada(self, fecha: date) -> None:
        self._fecha_programada = fecha
    
    def get_descripcion(self) -> str:
        return self._descripcion
    
    def set_descripcion(self, descripcion: str) -> None:
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripcion no puede estar vacia")
        self._descripcion = descripcion
    
    def get_estado(self) -> str:
        return self._estado
    
    def completar(self) -> None:
        """Marca la tarea como completada."""
        self._estado = "completada"
    
    def esta_pendiente(self) -> bool:
        """Verifica si la tarea esta pendiente."""
        return self._estado == "pendiente"
    
    def __str__(self) -> str:
        return (f"Tarea(id={self._id}, fecha={self._fecha_programada}, "
                f"descripcion='{self._descripcion}', estado='{self._estado}')")
    
    def __repr__(self) -> str:
        return self.__str__()

# ==============================================================================
# ARCHIVO 17/67: trabajador.py
# Directorio: entidades\personal
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal\trabajador.py
# ==============================================================================

from typing import List, TYPE_CHECKING, Optional  # ✅ Agregar Optional

if TYPE_CHECKING:
    from python_forestacion.entidades.personal.tarea import Tarea
    from python_forestacion.entidades.personal.apto_medico import AptoMedico

class Trabajador:
    """Entidad Trabajador - persona que ejecuta tareas agricolas."""
    
    def __init__(
        self,
        dni: int,
        nombre: str,
        tareas: List['Tarea'] = None
    ):
        self._dni = dni
        self._nombre = nombre
        self._tareas = tareas if tareas is not None else []
        self._apto_medico: Optional['AptoMedico'] = None  
    
    def get_dni(self) -> int:
        return self._dni
    
    def get_nombre(self) -> str:
        return self._nombre
    
    def set_nombre(self, nombre: str) -> None:
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
        self._nombre = nombre
    
    def get_tareas(self) -> List['Tarea']:
        return self._tareas.copy()  # Defensive copy
    
    def agregar_tarea(self, tarea: 'Tarea') -> None:
        """Agrega una tarea al trabajador."""
        self._tareas.append(tarea)
    
    def get_apto_medico(self) -> 'AptoMedico':
        return self._apto_medico
    
    def set_apto_medico(self, apto_medico: 'AptoMedico') -> None:
        self._apto_medico = apto_medico
    
    def tiene_apto_medico_valido(self) -> bool:
        """Verifica si el trabajador tiene apto medico valido."""
        return self._apto_medico is not None and self._apto_medico.esta_apto()
    
    def __str__(self) -> str:
        apto_info = "sin apto" if self._apto_medico is None else f"apto: {self._apto_medico.esta_apto()}"
        return (f"Trabajador(dni={self._dni}, nombre='{self._nombre}', "
                f"tareas={len(self._tareas)}, {apto_info})")
    
    def __repr__(self) -> str:
        return self.__str__()


################################################################################
# DIRECTORIO: entidades\terrenos
################################################################################

# ==============================================================================
# ARCHIVO 18/67: __init__.py
# Directorio: entidades\terrenos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\terrenos\__init__.py
# ==============================================================================

"""Entidades para gestion de terrenos y plantaciones."""

# ==============================================================================
# ARCHIVO 19/67: plantacion.py
# Directorio: entidades\terrenos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\terrenos\plantacion.py
# ==============================================================================

from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.entidades.personal.trabajador import Trabajador

class Plantacion:
    """Entidad Plantacion - representa una plantacion agricola."""
    
    def __init__(
        self, 
        nombre: str, 
        superficie: float, 
        agua: int
    ):
        self._nombre = nombre
        self._superficie = superficie
        self._agua = agua
        self._cultivos: List['Cultivo'] = []
        self._trabajadores: List['Trabajador'] = []  # US-017

    def get_nombre(self) -> str:
        return self._nombre
    
    def set_nombre(self, nombre: str) -> None:
        self._nombre = nombre
    
    def get_superficie(self) -> float:
        return self._superficie
    
    def set_superficie(self, superficie: float) -> None:
        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")
        self._superficie = superficie
    
    def get_agua(self) -> int:
        return self._agua
    
    def set_agua(self, agua: int) -> None:
        if agua < 0:
            raise ValueError("agua no puede ser negativa")
        self._agua = agua
    
    def get_cultivos(self) -> List['Cultivo']:
        return self._cultivos.copy()  # Defensive copy
    
    def agregar_cultivo(self, cultivo: 'Cultivo') -> None:
        """Agrega un cultivo a la plantacion."""
        self._cultivos.append(cultivo)
    
    def agregar_cultivos(self, cultivos: List['Cultivo']) -> None:
        """Agrega multiples cultivos a la plantacion."""
        self._cultivos.extend(cultivos)
    def get_trabajadores(self) -> List['Trabajador']:
        return self._trabajadores.copy()  # Defensive copy
    
    def agregar_trabajador(self, trabajador: 'Trabajador') -> None:
        """Agrega un trabajador a la plantacion."""
        self._trabajadores.append(trabajador)
    
    def set_trabajadores(self, trabajadores: List['Trabajador']) -> None:
        """Establece la lista completa de trabajadores (US-017)."""
        self._trabajadores = trabajadores.copy()  # Defensive copy
    
    def __str__(self) -> str:
        return (f"Plantacion(nombre='{self._nombre}', "
                f"superficie={self._superficie}m², "
                f"agua={self._agua}L, "
                f"cultivos={len(self._cultivos)}, "
                f"trabajadores={len(self._trabajadores)})")
    
    def __repr__(self) -> str:
        return self.__str__()

# ==============================================================================
# ARCHIVO 20/67: registro_forestal.py
# Directorio: entidades\terrenos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\terrenos\registro_forestal.py
# ==============================================================================

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion

class RegistroForestal:
    """Entidad RegistroForestal - documento oficial completo."""
    
    def __init__(
        self,
        id_padron: int,
        tierra: 'Tierra',
        plantacion: 'Plantacion', 
        propietario: str,
        avaluo: float
    ):
        self._id_padron = id_padron
        self._tierra = tierra
        self._plantacion = plantacion
        self._propietario = propietario
        self._avaluo = avaluo
    
    def get_id_padron(self) -> int:
        return self._id_padron
    
    def get_tierra(self) -> 'Tierra':
        return self._tierra
    
    def get_plantacion(self) -> 'Plantacion':
        return self._plantacion
    
    def get_propietario(self) -> str:
        return self._propietario
    
    def get_avaluo(self) -> float:
        return self._avaluo
    
    def set_propietario(self, propietario: str) -> None:
        if not propietario or not propietario.strip():
            raise ValueError("El propietario no puede estar vacio")
        self._propietario = propietario
    
    def set_avaluo(self, avaluo: float) -> None:
        if avaluo <= 0:
            raise ValueError("El avaluo debe ser un numero positivo")
        self._avaluo = avaluo
    
    def __str__(self) -> str:
        return (f"RegistroForestal(padron={self._id_padron}, "
                f"propietario='{self._propietario}', "
                f"avaluo=${self._avaluo:,.2f})")
    
    def __repr__(self) -> str:
        return self.__str__()

# ==============================================================================
# ARCHIVO 21/67: tierra.py
# Directorio: entidades\terrenos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\terrenos\tierra.py
# ==============================================================================

from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion

class Tierra:
    """Entidad Tierra - representa un terreno forestal catastrado."""
    
    def __init__(
        self, 
        id_padron_catastral: int, 
        superficie: float, 
        domicilio: str
    ):
        self._id_padron_catastral = id_padron_catastral
        self._superficie = superficie
        self._domicilio = domicilio
        self._finca: Optional['Plantacion'] = None
    
    def get_id_padron_catastral(self) -> int:
        return self._id_padron_catastral
    
    def get_superficie(self) -> float:
        return self._superficie
    
    def set_superficie(self, superficie: float) -> None:
        """Setter de superficie con validacion."""
        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")
        self._superficie = superficie
    
    def get_domicilio(self) -> str:
        return self._domicilio
    
    def set_domicilio(self, domicilio: str) -> None:
        self._domicilio = domicilio
    
    def get_finca(self) -> 'Plantacion':
        """Obtiene la plantacion asociada a esta tierra."""
        if self._finca is None:
            raise ValueError("No hay plantacion asociada a esta tierra")
        return self._finca
    
    def set_finca(self, finca: 'Plantacion') -> None:
        """Asocia una plantacion a esta tierra."""
        self._finca = finca
    
    def __str__(self) -> str:
        finca_info = "sin plantacion" if self._finca is None else f"con plantacion: {self._finca.get_nombre()}"
        return (f"Tierra(padron={self._id_padron_catastral}, "
                f"superficie={self._superficie}m², "
                f"domicilio='{self._domicilio}', "
                f"{finca_info})")
    
    def __repr__(self) -> str:
        return self.__str__()


################################################################################
# DIRECTORIO: excepciones
################################################################################

# ==============================================================================
# ARCHIVO 22/67: __init__.py
# Directorio: excepciones
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\__init__.py
# ==============================================================================

"""Excepciones personalizadas del sistema."""

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.persistencia_exception import PersistenciaException
from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException

__all__ = [
    'ForestacionException',
    'PersistenciaException', 
    'SuperficieInsuficienteException',
    'AguaAgotadaException'
]

# ==============================================================================
# ARCHIVO 23/67: agua_agotada_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\agua_agotada_exception.py
# ==============================================================================

from python_forestacion.excepciones.forestacion_exception import ForestacionException

class AguaAgotadaException(ForestacionException):
    """Excepcion para cuando no hay agua suficiente para riego."""
    
    def __init__(
        self, 
        user_message: str, 
        technical_message: str,
        agua_disponible: float,
        agua_requerida: float,
        contexto: str = None
    ):
        super().__init__(user_message, technical_message, contexto)
        self._agua_disponible = agua_disponible
        self._agua_requerida = agua_requerida
    
    def get_agua_disponible(self) -> float:
        return self._agua_disponible
    
    def get_agua_requerida(self) -> float:
        return self._agua_requerida
    
    def get_full_message(self) -> str:
        base = super().get_full_message()
        return f"{base} | Disponible: {self._agua_disponible}L | Requerida: {self._agua_requerida}L"

# ==============================================================================
# ARCHIVO 24/67: forestacion_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\forestacion_exception.py
# ==============================================================================

from abc import ABC
from typing import Optional

from abc import ABC
from typing import Optional

class ForestacionException(Exception, ABC):
    """Excepcion base para todas las excepciones del sistema forestal."""
    
    def __init__(
        self, 
        user_message: str, 
        technical_message: str, 
        contexto: Optional[str] = None
    ):
        self._user_message = user_message
        self._technical_message = technical_message
        self._contexto = contexto
        super().__init__(self._user_message)
    
    def get_user_message(self) -> str:
        return self._user_message
    
    def get_technical_message(self) -> str:
        return self._technical_message
    
    def get_contexto(self) -> Optional[str]:
        return self._contexto
    
    def get_full_message(self) -> str:
        base = f"Error: {self._user_message}"
        if self._contexto:
            base += f" | Contexto: {self._contexto}"
        return base

# ==============================================================================
# ARCHIVO 25/67: mensajes_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\mensajes_exception.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 26/67: persistencia_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\persistencia_exception.py
# ==============================================================================

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from typing import Optional

class PersistenciaException(ForestacionException):
    """Excepcion para errores de persistencia."""
    
    def __init__(
        self, 
        user_message: str, 
        technical_message: str,
        nombre_archivo: str,
        tipo_operacion: str,
        contexto: Optional[str] = None
    ):
        super().__init__(user_message, technical_message, contexto)
        self._nombre_archivo = nombre_archivo
        self._tipo_operacion = tipo_operacion
    
    def get_nombre_archivo(self) -> str:
        return self._nombre_archivo
    
    def get_tipo_operacion(self) -> str:
        return self._tipo_operacion
    
    def get_full_message(self) -> str:
        base = super().get_full_message()
        return f"{base} | Archivo: {self._nombre_archivo} | Operacion: {self._tipo_operacion}"

# ==============================================================================
# ARCHIVO 27/67: superficie_insuficiente_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\excepciones\superficie_insuficiente_exception.py
# ==============================================================================

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from forestacion_exception import ForestacionException
from python_forestacion.excepciones.forestacion_exception import ForestacionException

class SuperficieInsuficienteException(ForestacionException):
    """Excepcion para cuando no hay superficie suficiente."""
    
    def __init__(
        self, 
        user_message: str, 
        technical_message: str,
        superficie_requerida: float,
        superficie_disponible: float,
        contexto: str = None
    ):
        super().__init__(user_message, technical_message, contexto)
        self._superficie_requerida = superficie_requerida
        self._superficie_disponible = superficie_disponible
    
    def get_superficie_requerida(self) -> float:
        return self._superficie_requerida
    
    def get_superficie_disponible(self) -> float:
        return self._superficie_disponible
    
    def get_full_message(self) -> str:
        base = super().get_full_message()
        return f"{base} | Requerida: {self._superficie_requerida}m² | Disponible: {self._superficie_disponible}m²"


################################################################################
# DIRECTORIO: patrones
################################################################################

# ==============================================================================
# ARCHIVO 28/67: __init__.py
# Directorio: patrones
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: patrones\factory
################################################################################

# ==============================================================================
# ARCHIVO 29/67: __init__.py
# Directorio: patrones\factory
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\factory\__init__.py
# ==============================================================================

"""Patrones Factory para creacion de objetos."""

from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory

__all__ = ['CultivoFactory']

# ==============================================================================
# ARCHIVO 30/67: cultivo_factory.py
# Directorio: patrones\factory
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\factory\cultivo_factory.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: patrones\observer
################################################################################

# ==============================================================================
# ARCHIVO 31/67: __init__.py
# Directorio: patrones\observer
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\observer\__init__.py
# ==============================================================================

"""Patron Observer para notificaciones de eventos."""

from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.patrones.observer.observer import Observer

__all__ = ['Observable', 'Observer']

# ==============================================================================
# ARCHIVO 32/67: observable.py
# Directorio: patrones\observer
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\observer\observable.py
# ==============================================================================

from typing import Generic, TypeVar, List
from abc import ABC
from python_forestacion.patrones.observer.observer import Observer

T = TypeVar('T')

class Observable(Generic[T], ABC):
    """Clase base para objetos observables (sujetos)."""
    
    def __init__(self):
        self._observadores: List[Observer[T]] = []
    
    def agregar_observador(self, observador: Observer[T]) -> None:
        """Agrega un observador a la lista."""
        if observador not in self._observadores:
            self._observadores.append(observador)
    
    def eliminar_observador(self, observador: Observer[T]) -> None:
        """Elimina un observador de la lista."""
        if observador in self._observadores:
            self._observadores.remove(observador)
    
    def notificar_observadores(self, evento: T) -> None:
        """Notifica a todos los observadores registrados."""
        for observador in self._observadores:
            try:
                observador.actualizar(evento)
            except Exception as e:
                print(f"Error notificando observador {observador}: {e}")
    
    def get_cantidad_observadores(self) -> int:
        """Obtiene la cantidad de observadores registrados."""
        return len(self._observadores)
    
    def limpiar_observadores(self) -> None:
        """Elimina todos los observadores."""
        self._observadores.clear()

# ==============================================================================
# ARCHIVO 33/67: observer.py
# Directorio: patrones\observer
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\observer\observer.py
# ==============================================================================

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar('T')

class Observer(Generic[T], ABC):
    """Interfaz para observadores que reciben notificaciones."""
    
    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """
        Método llamado cuando el observable notifica un cambio.
        
        Args:
            evento: Datos del evento notificado
        """
        pass


################################################################################
# DIRECTORIO: patrones\observer\eventos
################################################################################

# ==============================================================================
# ARCHIVO 34/67: __init__.py
# Directorio: patrones\observer\eventos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\observer\eventos\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 35/67: evento_plantación.py
# Directorio: patrones\observer\eventos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\observer\eventos\evento_plantación.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 36/67: evento_sensor.py
# Directorio: patrones\observer\eventos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\observer\eventos\evento_sensor.py
# ==============================================================================




################################################################################
# DIRECTORIO: patrones\singleton
################################################################################

# ==============================================================================
# ARCHIVO 37/67: __init__.py
# Directorio: patrones\singleton
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\singleton\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 38/67: cultivo_service_registry.py
# Directorio: patrones\singleton
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\singleton\cultivo_service_registry.py
# ==============================================================================

from threading import Lock
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService

class CultivoServiceRegistry:
    """Singleton Registry para dispatch polimorfico de servicios de cultivos."""
    
    _instance = None
    _lock = Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._inicializar_servicios()
        return cls._instance
    
    @classmethod
    def get_instance(cls):
        """Obtiene la instancia singleton del registry."""
        if cls._instance is None:
            cls()
        return cls._instance
    
    def _inicializar_servicios(self):
        """Inicializa todos los servicios y registra los handlers."""
        # Inicializar servicios
        self._pino_service = PinoService()
        self._olivo_service = OlivoService()
        self._lechuga_service = LechugaService()
        self._zanahoria_service = ZanahoriaService()
        
        # Registrar handlers de absorcion de agua
        self._absorber_agua_handlers = {
            Pino: self._absorber_agua_pino,
            Olivo: self._absorber_agua_olivo,
            Lechuga: self._absorber_agua_lechuga,
            Zanahoria: self._absorber_agua_zanahoria
        }
        
        # Registrar handlers de mostrar datos
        self._mostrar_datos_handlers = {
            Pino: self._mostrar_datos_pino,
            Olivo: self._mostrar_datos_olivo,
            Lechuga: self._mostrar_datos_lechuga,
            Zanahoria: self._mostrar_datos_zanahoria
        }
        
        # Registrar handlers de crecimiento
        self._hacer_crecer_handlers = {
            Pino: self._hacer_crecer_pino,
            Olivo: self._hacer_crecer_olivo
            # Lechuga y Zanahoria no crecen en altura
        }
    
    # Handlers para absorcion de agua
    def _absorber_agua_pino(self, cultivo, fecha, temperatura, humedad):
        return self._pino_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _absorber_agua_olivo(self, cultivo, fecha, temperatura, humedad):
        return self._olivo_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _absorber_agua_lechuga(self, cultivo, fecha, temperatura, humedad):
        return self._lechuga_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _absorber_agua_zanahoria(self, cultivo, fecha, temperatura, humedad):
        return self._zanahoria_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    # Handlers para mostrar datos
    def _mostrar_datos_pino(self, cultivo):
        return self._pino_service.mostrar_datos(cultivo)
    
    def _mostrar_datos_olivo(self, cultivo):
        return self._olivo_service.mostrar_datos(cultivo)
    
    def _mostrar_datos_lechuga(self, cultivo):
        return self._lechuga_service.mostrar_datos(cultivo)
    
    def _mostrar_datos_zanahoria(self, cultivo):
        return self._zanahoria_service.mostrar_datos(cultivo)
    
    # Handlers para crecimiento
    def _hacer_crecer_pino(self, cultivo):
        return self._pino_service.hacer_crecer(cultivo)
    
    def _hacer_crecer_olivo(self, cultivo):
        return self._olivo_service.hacer_crecer(cultivo)
    
    # Métodos públicos
    def absorber_agua(self, cultivo, fecha=None, temperatura=20.0, humedad=50.0):
        """Hace que un cultivo absorba agua (dispatch polimorfico)."""
        tipo = type(cultivo)
        if tipo not in self._absorber_agua_handlers:
            raise ValueError(f"Tipo de cultivo no soportado: {tipo}")
        
        return self._absorber_agua_handlers[tipo](cultivo, fecha, temperatura, humedad)
    
    def mostrar_datos(self, cultivo):
        """Muestra los datos de un cultivo (dispatch polimorfico)."""
        tipo = type(cultivo)
        if tipo not in self._mostrar_datos_handlers:
            raise ValueError(f"Tipo de cultivo no soportado: {tipo}")
        
        return self._mostrar_datos_handlers[tipo](cultivo)
    
    def hacer_crecer(self, cultivo):
        """Hace crecer un cultivo en altura si corresponde."""
        tipo = type(cultivo)
        if tipo in self._hacer_crecer_handlers:
            return self._hacer_crecer_handlers[tipo](cultivo)
        # Si no tiene handler, no hace nada (hortalizas no crecen)


################################################################################
# DIRECTORIO: patrones\strategy
################################################################################

# ==============================================================================
# ARCHIVO 39/67: __init__.py
# Directorio: patrones\strategy
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\__init__.py
# ==============================================================================

"""Patrones Strategy para algoritmos intercambiables."""

from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy

__all__ = ['AbsorcionAguaStrategy']

# ==============================================================================
# ARCHIVO 40/67: absorcion_agua_strategy.py
# Directorio: patrones\strategy
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\absorcion_agua_strategy.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: patrones\strategy\impl
################################################################################

# ==============================================================================
# ARCHIVO 41/67: __init__.py
# Directorio: patrones\strategy\impl
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\impl\__init__.py
# ==============================================================================

"""Implementaciones de estrategias."""

from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy

__all__ = [
    'AbsorcionSeasonalStrategy',
    'AbsorcionConstanteStrategy'
]

# ==============================================================================
# ARCHIVO 42/67: absorcion_constante_strategy.py
# Directorio: patrones\strategy\impl
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\impl\absorcion_constante_strategy.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 43/67: absorcion_seasonal_strategy.py
# Directorio: patrones\strategy\impl
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\patrones\strategy\impl\absorcion_seasonal_strategy.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: riego
################################################################################

# ==============================================================================
# ARCHIVO 44/67: __init__.py
# Directorio: riego
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\__init__.py
# ==============================================================================

"""Sistema de riego automatizado."""


################################################################################
# DIRECTORIO: riego\control
################################################################################

# ==============================================================================
# ARCHIVO 45/67: __init__.py
# Directorio: riego\control
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\control\__init__.py
# ==============================================================================

"""Controladores para el sistema de riego."""

from python_forestacion.riego.control.control_riego_task import ControlRiegoTask

__all__ = ['ControlRiegoTask']

# ==============================================================================
# ARCHIVO 46/67: control_riego_task.py
# Directorio: riego\control
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\control\control_riego_task.py
# ==============================================================================

import threading
import time
from python_forestacion.patrones.observer.observer import Observer
from python_forestacion.constantes import (
    INTERVALO_CONTROL_RIEGO,
    TEMP_MIN_RIEGO,
    TEMP_MAX_RIEGO,
    HUMEDAD_MAX_RIEGO
)

import threading
import time
from typing import Optional
from python_forestacion.patrones.observer.observer import Observer
from python_forestacion.constantes import (
    INTERVALO_CONTROL_RIEGO,
    TEMP_MIN_RIEGO,
    TEMP_MAX_RIEGO,
    HUMEDAD_MAX_RIEGO
)

class ControlRiegoTask(threading.Thread, Observer[float]):
    """Controlador que observa sensores y riega automaticamente."""
    
    def __init__(
        self,
        sensor_temperatura,
        sensor_humedad,
        plantacion,
        plantacion_service
    ):
        threading.Thread.__init__(self)
        Observer.__init__(self)
        
        self._sensor_temperatura = sensor_temperatura
        self._sensor_humedad = sensor_humedad
        self._plantacion = plantacion
        self._plantacion_service = plantacion_service
        
        self._detenido = threading.Event()
        self.daemon = True  # Thread daemon
        
        # Estado actual
        self._ultima_temperatura: Optional[float] = None
        self._ultima_humedad: Optional[float] = None
        self._riegos_realizados = 0
        
        # Registrar este controlador como observador de los sensores
        self._sensor_temperatura.agregar_observador(self)
        self._sensor_humedad.agregar_observador(self)
        
        # Identificar de qué sensor vienen los datos
        self._sensor_temperatura_id = id(sensor_temperatura)
        self._sensor_humedad_id = id(sensor_humedad)
    
    def run(self) -> None:
        """Bucle principal del controlador de riego."""
        print("[ControlRiego] Iniciando controlador de riego automatico...")
        print(f"[ControlRiego] Observando sensor temperatura (id: {self._sensor_temperatura_id})")
        print(f"[ControlRiego] Observando sensor humedad (id: {self._sensor_humedad_id})")
        
        while not self._detenido.is_set():
            try:
                # Evaluar condiciones cada 2.5 segundos
                self._evaluar_condiciones_riego()
                time.sleep(INTERVALO_CONTROL_RIEGO)
                
            except Exception as e:
                print(f"[ControlRiego] Error en controlador: {e}")
    
    def actualizar(self, evento: float) -> None:
        """
        Método llamado cuando los sensores notifican nuevas lecturas.
        Distingue entre temperatura y humedad por el ID del sensor.
        
        Args:
            evento: Valor de temperatura o humedad
        """
        # Obtener el ID del thread actual (que sería el sensor que está notificando)
        import threading
        current_thread = threading.current_thread()
        
        # Determinar de qué sensor viene el dato
        if id(current_thread) == self._sensor_temperatura_id:
            self._ultima_temperatura = evento
            print(f"[ControlRiego] 📡 Temperatura actualizada: {evento}°C")
        elif id(current_thread) == self._sensor_humedad_id:
            self._ultima_humedad = evento
            print(f"[ControlRiego] 📡 Humedad actualizada: {evento}%")
        else:
            print(f"[ControlRiego] ⚠️  Evento de sensor desconocido: {evento}")
    
    def _evaluar_condiciones_riego(self) -> None:
        """Evalua las condiciones ambientales y decide si regar."""
        if self._ultima_temperatura is None or self._ultima_humedad is None:
            # Esperar hasta tener ambos datos
            if self._ultima_temperatura is None:
                print("[ControlRiego] ⏳ Esperando datos de temperatura...")
            if self._ultima_humedad is None:
                print("[ControlRiego] ⏳ Esperando datos de humedad...")
            return
        
        # Mostrar condiciones actuales
        condiciones_info = f"T: {self._ultima_temperatura}°C, H: {self._ultima_humedad}%"
        
        # Verificar condiciones para riego
        temp_ok = TEMP_MIN_RIEGO <= self._ultima_temperatura <= TEMP_MAX_RIEGO
        humedad_ok = self._ultima_humedad < HUMEDAD_MAX_RIEGO
        condiciones_cumplidas = temp_ok and humedad_ok
        
        if condiciones_cumplidas:
            print(f"[ControlRiego] ✅ Condiciones optimas - {condiciones_info}")
            self._realizar_riego_automatico()
        else:
            # Mostrar por qué no se riega
            if not temp_ok:
                print(f"[ControlRiego] ❌ Temperatura fuera de rango - {condiciones_info}")
            elif not humedad_ok:
                print(f"[ControlRiego] ❌ Humedad muy alta - {condiciones_info}")
    
    def _realizar_riego_automatico(self) -> None:
        """Realiza el riego automatico de la plantacion."""
        try:
            print(f"[ControlRiego] 💧 Iniciando riego automatico...")
            
            # Realizar riego
            resumen = self._plantacion_service.regar(self._plantacion)
            
            self._riegos_realizados += 1
            print(f"[ControlRiego] ✅ Riego #{self._riegos_realizados} completado exitosamente")
            print(f"[ControlRiego]   Agua consumida: {resumen['agua_consumida']}L")
            print(f"[ControlRiego]   Cultivos regados: {resumen['cultivos_regados']}")
            print(f"[ControlRiego]   Agua absorbida total: {resumen['agua_absorbida_total']}L")
            
            # Mostrar detalle por tipo
            for tipo, datos in resumen['detalle_por_tipo'].items():
                print(f"[ControlRiego]   - {tipo}: {datos['cantidad']} cultivos, {datos['agua_absorbida']}L absorbida")
            
        except Exception as e:
            print(f"[ControlRiego] ❌ Error en riego automatico: {e}")
    
    def detener(self) -> None:
        """Solicita la detencion del thread."""
        self._detenido.set()
        print("[ControlRiego] 🛑 Deteniendo controlador de riego...")
        
        # Desregistrarse de los sensores
        if hasattr(self._sensor_temperatura, 'eliminar_observador'):
            self._sensor_temperatura.eliminar_observador(self)
        if hasattr(self._sensor_humedad, 'eliminar_observador'):
            self._sensor_humedad.eliminar_observador(self)
    
    def get_estadisticas(self) -> dict:
        """Obtiene estadisticas del controlador."""
        return {
            "riegos_realizados": self._riegos_realizados,
            "ultima_temperatura": self._ultima_temperatura,
            "ultima_humedad": self._ultima_humedad,
            "condiciones_actuales": self._obtener_condiciones_actuales(),
            "observando_sensores": {
                "temperatura": self._sensor_temperatura_id,
                "humedad": self._sensor_humedad_id
            }
        }
    
    def _obtener_condiciones_actuales(self) -> str:
        """Obtiene descripcion de las condiciones actuales."""
        if self._ultima_temperatura is None or self._ultima_humedad is None:
            return "Esperando datos de sensores..."
        
        temp_ok = TEMP_MIN_RIEGO <= self._ultima_temperatura <= TEMP_MAX_RIEGO
        humedad_ok = self._ultima_humedad < HUMEDAD_MAX_RIEGO
        
        if temp_ok and humedad_ok:
            return f"Óptimas para riego (T: {self._ultima_temperatura}°C, H: {self._ultima_humedad}%)"
        elif not temp_ok:
            return f"Temperatura fuera de rango (T: {self._ultima_temperatura}°C, H: {self._ultima_humedad}%)"
        else:
            return f"Humedad muy alta (T: {self._ultima_temperatura}°C, H: {self._ultima_humedad}%)"
    
    def __str__(self) -> str:
        stats = self.get_estadisticas()
        return f"ControlRiegoTask(riegos={stats['riegos_realizados']}, estado={stats['condiciones_actuales']})" 


################################################################################
# DIRECTORIO: riego\sensores
################################################################################

# ==============================================================================
# ARCHIVO 47/67: __init__.py
# Directorio: riego\sensores
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\sensores\__init__.py
# ==============================================================================

"""Sensores ambientales para el sistema de riego."""

from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask

__all__ = [
    'TemperaturaReaderTask',
    'HumedadReaderTask'
]

# ==============================================================================
# ARCHIVO 48/67: humedad_reader_task.py
# Directorio: riego\sensores
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\sensores\humedad_reader_task.py
# ==============================================================================

import threading
import time
import random
from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.constantes import (
    INTERVALO_SENSOR_HUMEDAD,
    SENSOR_HUMEDAD_MIN,
    SENSOR_HUMEDAD_MAX
)

class HumedadReaderTask(threading.Thread, Observable[float]):
    """Sensor de humedad que notifica lecturas cada 3 segundos."""
    
    def __init__(self):
        threading.Thread.__init__(self)
        Observable.__init__(self)
        
        self._detenido = threading.Event()
        self.daemon = True  # Thread daemon
        self._ultima_humedad = None
        self._lecturas_realizadas = 0
        
        # Identificador único para este sensor
        self._sensor_id = f"HUM_{id(self)}"
    
    def run(self) -> None:
        """Bucle principal del sensor de humedad."""
        print(f"[{self._sensor_id}] Iniciando sensor de humedad...")
        
        while not self._detenido.is_set():
            try:
                # Leer humedad (simulada)
                humedad = self._leer_humedad()
                self._ultima_humedad = humedad
                self._lecturas_realizadas += 1
                
                # Notificar a observadores
                print(f"[{self._sensor_id}] 💧 Lectura #{self._lecturas_realizadas}: {humedad}%")
                self.notificar_observadores(humedad)
                
                # Esperar intervalo
                time.sleep(INTERVALO_SENSOR_HUMEDAD)
                
            except Exception as e:
                print(f"[{self._sensor_id}] Error: {e}")
    
    def _leer_humedad(self) -> float:
        """Simula la lectura de humedad del sensor."""
        # Generar humedad aleatoria entre 0% y 100%
        humedad = random.uniform(SENSOR_HUMEDAD_MIN, SENSOR_HUMEDAD_MAX)
        return round(humedad, 1)
    
    def detener(self) -> None:
        """Solicita la detencion del thread."""
        self._detenido.set()
        print(f"[{self._sensor_id}] Deteniendo sensor...")
    
    def get_ultima_humedad(self) -> float:
        """Obtiene la ultima humedad leida."""
        return self._ultima_humedad
    
    def get_estadisticas(self) -> dict:
        """Obtiene estadisticas del sensor."""
        return {
            "sensor_id": self._sensor_id,
            "lecturas_realizadas": self._lecturas_realizadas,
            "ultima_humedad": self._ultima_humedad,
            "observadores": self.get_cantidad_observadores()
        }
    
    def __str__(self) -> str:
        return f"HumedadReaderTask(id={self._sensor_id}, observadores={self.get_cantidad_observadores()})"

# ==============================================================================
# ARCHIVO 49/67: temperatura_reader_task.py
# Directorio: riego\sensores
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\sensores\temperatura_reader_task.py
# ==============================================================================

import threading
import time
import random
from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.constantes import (
    INTERVALO_SENSOR_TEMPERATURA,
    SENSOR_TEMP_MIN,
    SENSOR_TEMP_MAX
)

class TemperaturaReaderTask(threading.Thread, Observable[float]):
    """Sensor de temperatura que notifica lecturas cada 2 segundos."""
    
    def __init__(self):
        threading.Thread.__init__(self)
        Observable.__init__(self)
        
        self._detenido = threading.Event()
        self.daemon = True  # Thread daemon
        self._ultima_temperatura = None
        self._lecturas_realizadas = 0
        
        # Identificador único para este sensor
        self._sensor_id = f"TEMP_{id(self)}"
    
    def run(self) -> None:
        """Bucle principal del sensor de temperatura."""
        print(f"[{self._sensor_id}] Iniciando sensor de temperatura...")
        
        while not self._detenido.is_set():
            try:
                # Leer temperatura (simulada)
                temperatura = self._leer_temperatura()
                self._ultima_temperatura = temperatura
                self._lecturas_realizadas += 1
                
                # Notificar a observadores
                print(f"[{self._sensor_id}] 📊 Lectura #{self._lecturas_realizadas}: {temperatura}°C")
                self.notificar_observadores(temperatura)
                
                # Esperar intervalo
                time.sleep(INTERVALO_SENSOR_TEMPERATURA)
                
            except Exception as e:
                print(f"[{self._sensor_id}] Error: {e}")
    
    def _leer_temperatura(self) -> float:
        """Simula la lectura de temperatura del sensor."""
        # Generar temperatura aleatoria entre -25°C y 50°C
        temperatura = random.uniform(SENSOR_TEMP_MIN, SENSOR_TEMP_MAX)
        return round(temperatura, 1)
    
    def detener(self) -> None:
        """Solicita la detencion del thread."""
        self._detenido.set()
        print(f"[{self._sensor_id}] Deteniendo sensor...")
    
    def get_ultima_temperatura(self) -> float:
        """Obtiene la ultima temperatura leida."""
        return self._ultima_temperatura
    
    def get_estadisticas(self) -> dict:
        """Obtiene estadisticas del sensor."""
        return {
            "sensor_id": self._sensor_id,
            "lecturas_realizadas": self._lecturas_realizadas,
            "ultima_temperatura": self._ultima_temperatura,
            "observadores": self.get_cantidad_observadores()
        }
    
    def __str__(self) -> str:
        return f"TemperaturaReaderTask(id={self._sensor_id}, observadores={self.get_cantidad_observadores()})"


################################################################################
# DIRECTORIO: servicios
################################################################################

# ==============================================================================
# ARCHIVO 50/67: __init__.py
# Directorio: servicios
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\__init__.py
# ==============================================================================

"""Servicios de logica de negocio."""
"""Servicios para gestion de cultivos."""

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService
from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry

__all__ = [
    'CultivoService',
    'ArbolService',
    'PinoService', 
    'OlivoService',
    'LechugaService',
    'ZanahoriaService',
    'CultivoServiceRegistry'
]


################################################################################
# DIRECTORIO: servicios\cultivos
################################################################################

# ==============================================================================
# ARCHIVO 51/67: __init__.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 52/67: arbol_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\arbol_service.py
# ==============================================================================

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy

class ArbolService(CultivoService):
    """Servicio base para arboles (Pino, Olivo)."""
    
    def __init__(self, estrategia_absorcion: AbsorcionAguaStrategy):
        super().__init__(estrategia_absorcion)
    
    def _mostrar_datos_arbol(self, cultivo) -> None:
        """Muestra datos especificos de arboles."""
        self._mostrar_datos_base(cultivo)
        print(f"ID: {cultivo.get_id()}")
        print(f"Altura: {cultivo.get_altura()} m")

# ==============================================================================
# ARCHIVO 53/67: cultivo_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\cultivo_service.py
# ==============================================================================

from abc import ABC, abstractmethod
from datetime import date
from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy

class CultivoService(ABC):
    """Servicio base abstracto para todos los servicios de cultivos."""
    
    def __init__(self, estrategia_absorcion: AbsorcionAguaStrategy):
        self._estrategia_absorcion = estrategia_absorcion
    
    def absorver_agua(
        self,
        cultivo,
        fecha: date = None,
        temperatura: float = 20.0,
        humedad: float = 50.0
    ) -> int:
        """
        Hace que un cultivo absorba agua usando la estrategia configurada.
        
        Args:
            cultivo: Cultivo que absorbe agua
            fecha: Fecha actual (por defecto hoy)
            temperatura: Temperatura ambiental
            humedad: Humedad ambiental
            
        Returns:
            int: Cantidad de agua absorbida
        """
        if fecha is None:
            fecha = date.today()
        
        agua_absorvida = self._estrategia_absorcion.calcular_absorcion(
            cultivo, fecha, temperatura, humedad
        )
        
        # Actualizar agua del cultivo
        agua_actual = cultivo.get_agua()
        cultivo.set_agua(agua_actual + agua_absorvida)
        
        return agua_absorvida
    
    @abstractmethod
    def mostrar_datos(self, cultivo) -> None:
        """Muestra los datos especificos del tipo de cultivo."""
        pass
    
    def _mostrar_datos_base(self, cultivo) -> None:
        """Muestra los datos base comunes a todos los cultivos."""
        print(f"Cultivo: {cultivo.__class__.__name__}")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")

# ==============================================================================
# ARCHIVO 54/67: cultivo_service_registry.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\cultivo_service_registry.py
# ==============================================================================

from threading import Lock
from typing import Dict, Type, Callable
from datetime import date

# Importaciones necesarias para los handlers
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

class CultivoServiceRegistry:
    """
    Registry central para servicios de cultivos - Implementa Singleton pattern.
    Elimina cascadas de isinstance() mediante dispatch polimorfico.
    """
    
    _instance = None
    _lock = Lock()
    
    def __new__(cls):
        """Implementacion Singleton con double-checked locking thread-safe."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._inicializar_servicios()
        return cls._instance
    
    @classmethod
    def get_instance(cls):
        """Metodo de clase para obtener la instancia singleton."""
        if cls._instance is None:
            cls()
        return cls._instance
    
    def _inicializar_servicios(self):
        """Inicializa todos los servicios y handlers del registry."""
        # Importar servicios aquí para evitar imports circulares
        from python_forestacion.servicios.cultivos.pino_service import PinoService
        from python_forestacion.servicios.cultivos.olivo_service import OlivoService
        from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
        from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService
        
        # Inicializar servicios
        self._pino_service = PinoService()
        self._olivo_service = OlivoService()
        self._lechuga_service = LechugaService()
        self._zanahoria_service = ZanahoriaService()
        
        # Diccionarios de handlers para dispatch polimorfico
        self._absorber_agua_handlers: Dict[Type[Cultivo], Callable] = {
            Pino: self._absorber_agua_pino,
            Olivo: self._absorber_agua_olivo,
            Lechuga: self._absorber_agua_lechuga,
            Zanahoria: self._absorber_agua_zanahoria
        }
        
        self._mostrar_datos_handlers: Dict[Type[Cultivo], Callable] = {
            Pino: self._mostrar_datos_pino,
            Olivo: self._mostrar_datos_olivo,
            Lechuga: self._mostrar_datos_lechuga,
            Zanahoria: self._mostrar_datos_zanahoria
        }
        
        self._hacer_crecer_handlers: Dict[Type[Cultivo], Callable] = {
            Pino: self._hacer_crecer_pino,
            Olivo: self._hacer_crecer_olivo,
            # Lechuga y Zanahoria no crecen en altura
        }
    
    # === METODOS PUBLICOS ===
    
    def absorber_agua(self, cultivo: Cultivo, fecha: date = None, temperatura: float = 20.0, humedad: float = 50.0) -> int:
        """
        Despacho polimorfico para absorber agua segun tipo de cultivo.
        
        Args:
            cultivo: Cultivo a regar
            fecha: Fecha para calculos estacionales
            temperatura: Temperatura ambiental
            humedad: Humedad ambiental
            
        Returns:
            int: Cantidad de agua absorbida
            
        Raises:
            ValueError: Si el tipo de cultivo no esta registrado
        """
        tipo = type(cultivo)
        if tipo not in self._absorber_agua_handlers:
            raise ValueError(f"Tipo de cultivo desconocido: {tipo}")
        
        return self._absorber_agua_handlers[tipo](cultivo, fecha, temperatura, humedad)
    
    def mostrar_datos(self, cultivo: Cultivo) -> None:
        """
        Despacho polimorfico para mostrar datos especificos del cultivo.
        
        Args:
            cultivo: Cultivo a mostrar
            
        Raises:
            ValueError: Si el tipo de cultivo no esta registrado
        """
        tipo = type(cultivo)
        if tipo not in self._mostrar_datos_handlers:
            raise ValueError(f"Tipo de cultivo desconocido: {tipo}")
        
        self._mostrar_datos_handlers[tipo](cultivo)
    
    def hacer_crecer(self, cultivo: Cultivo) -> None:
        """
        Despacho polimorfico para hacer crecer cultivos (solo arboles).
        
        Args:
            cultivo: Cultivo a hacer crecer
        """
        tipo = type(cultivo)
        if tipo in self._hacer_crecer_handlers:
            self._hacer_crecer_handlers[tipo](cultivo)
    
    # === HANDLERS PARA PINO ===
    
    def _absorber_agua_pino(self, cultivo: Pino, fecha: date, temperatura: float, humedad: float) -> int:
        """Handler especifico para absorber agua de Pino."""
        return self._pino_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _mostrar_datos_pino(self, cultivo: Pino) -> None:
        """Handler especifico para mostrar datos de Pino."""
        self._pino_service.mostrar_datos(cultivo)
    
    def _hacer_crecer_pino(self, cultivo: Pino) -> None:
        """Handler especifico para hacer crecer Pino."""
        self._pino_service.hacer_crecer(cultivo)
    
    # === HANDLERS PARA OLIVO ===
    
    def _absorber_agua_olivo(self, cultivo: Olivo, fecha: date, temperatura: float, humedad: float) -> int:
        """Handler especifico para absorber agua de Olivo."""
        return self._olivo_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _mostrar_datos_olivo(self, cultivo: Olivo) -> None:
        """Handler especifico para mostrar datos de Olivo."""
        self._olivo_service.mostrar_datos(cultivo)
    
    def _hacer_crecer_olivo(self, cultivo: Olivo) -> None:
        """Handler especifico para hacer crecer Olivo."""
        self._olivo_service.hacer_crecer(cultivo)
    
    # === HANDLERS PARA LECHUGA ===
    
    def _absorber_agua_lechuga(self, cultivo: Lechuga, fecha: date, temperatura: float, humedad: float) -> int:
        """Handler especifico para absorber agua de Lechuga."""
        return self._lechuga_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _mostrar_datos_lechuga(self, cultivo: Lechuga) -> None:
        """Handler especifico para mostrar datos de Lechuga."""
        self._lechuga_service.mostrar_datos(cultivo)
    
    # === HANDLERS PARA ZANAHORIA ===
    
    def _absorber_agua_zanahoria(self, cultivo: Zanahoria, fecha: date, temperatura: float, humedad: float) -> int:
        """Handler especifico para absorber agua de Zanahoria."""
        return self._zanahoria_service.absorver_agua(cultivo, fecha, temperatura, humedad)
    
    def _mostrar_datos_zanahoria(self, cultivo: Zanahoria) -> None:
        """Handler especifico para mostrar datos de Zanahoria."""
        self._zanahoria_service.mostrar_datos(cultivo)
    
    # === METODOS DE VERIFICACION ===
    
    def verificar_singleton(self) -> bool:
        """Verifica que el Singleton este funcionando correctamente."""
        instancia1 = CultivoServiceRegistry()
        instancia2 = CultivoServiceRegistry()
        instancia3 = CultivoServiceRegistry.get_instance()
        
        return (instancia1 is instancia2 and 
                instancia2 is instancia3 and 
                instancia1 is instancia3)
    
    def get_cantidad_handlers(self) -> dict:
        """Obtiene estadisticas de handlers registrados."""
        return {
            "absorber_agua": len(self._absorber_agua_handlers),
            "mostrar_datos": len(self._mostrar_datos_handlers),
            "hacer_crecer": len(self._hacer_crecer_handlers),
            "tipos_registrados": list(self._absorber_agua_handlers.keys())
        }
    
    def __str__(self) -> str:
        return f"CultivoServiceRegistry(handlers={self.get_cantidad_handlers()})"
    
    def __repr__(self) -> str:
        return self.__str__()

# ==============================================================================
# ARCHIVO 55/67: lechuga_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\lechuga_service.py
# ==============================================================================

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.constantes import ABSORCION_CONSTANTE_LECHUGA

class LechugaService(CultivoService):
    """Servicio para operaciones especificas de Lechuga."""
    
    def __init__(self):
        # Lechuga usa estrategia constante de 1L
        super().__init__(AbsorcionConstanteStrategy(ABSORCION_CONSTANTE_LECHUGA))
    
    def mostrar_datos(self, cultivo: Lechuga) -> None:
        """Muestra datos especificos de la Lechuga."""
        self._mostrar_datos_base(cultivo)
        print(f"Variedad: {cultivo.get_variedad()}")
        print(f"Invernadero: {'Si' if cultivo.get_invernadero() else 'No'}")

# ==============================================================================
# ARCHIVO 56/67: olivo_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\olivo_service.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 57/67: pino_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\pino_service.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 58/67: zanahoria_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\cultivos\zanahoria_service.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: servicios\negocio
################################################################################

# ==============================================================================
# ARCHIVO 59/67: __init__.py
# Directorio: servicios\negocio
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\negocio\__init__.py
# ==============================================================================

"""Servicios de negocio de alto nivel."""

from python_forestacion.servicios.negocio.fincas_service import FincasService
from python_forestacion.servicios.negocio.paquete import Paquete

__all__ = [
    'FincasService',
    'Paquete'
]

# ==============================================================================
# ARCHIVO 60/67: fincas_service.py
# Directorio: servicios\negocio
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\negocio\fincas_service.py
# ==============================================================================

from typing import Dict, Type, TypeVar, Generic, List, TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
    from python_forestacion.entidades.cultivos.cultivo import Cultivo

from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.servicios.negocio.paquete import Paquete

T = TypeVar('T', bound='Cultivo')

class FincasService:
    """Servicio para operaciones de negocio sobre multiples fincas."""
    
    def __init__(self):
        self._fincas: Dict[int, RegistroForestal] = {}  # ID padron -> Registro
        self._contador_paquetes = 0
    
    def add_finca(self, registro: RegistroForestal) -> None:
        """
        Agrega una finca al sistema.
        
        Args:
            registro: RegistroForestal a agregar
        """
        id_padron = registro.get_id_padron()
        
        if id_padron in self._fincas:
            raise ValueError(f"Ya existe una finca con padron {id_padron}")
        
        self._fincas[id_padron] = registro
        print(f"[FincasService] Finca agregada: {registro.get_propietario()} (Padron: {id_padron})")
    
    def buscar_finca(self, id_padron: int) -> RegistroForestal:
        """
        Busca una finca por ID de padron.
        
        Args:
            id_padron: ID del padron a buscar
            
        Returns:
            RegistroForestal: Finca encontrada
            
        Raises:
            ValueError: Si no se encuentra la finca
        """
        if id_padron not in self._fincas:
            raise ValueError(f"No se encontro finca con padron {id_padron}")
        
        return self._fincas[id_padron]
    
    def fumigar(self, id_padron: int, plaguicida: str) -> None:
        """
        Fumiga una plantacion completa con plaguicida especifico.
        
        Args:
            id_padron: ID de la finca a fumigar
            plaguicida: Tipo de plaguicida a aplicar
            
        Raises:
            ValueError: Si no se encuentra la finca
        """
        finca = self.buscar_finca(id_padron)
        plantacion = finca.get_plantacion()
        
        print(f"Fumigando plantacion '{plantacion.get_nombre()}' con: {plaguicida}")
        print(f"🌿 Fumigacion completada en {len(plantacion.get_cultivos())} cultivos")
    
    def cosechar_y_empaquetar(self, tipo_cultivo: Type[T]) -> Paquete[T]:
        """
        Cosecha todos los cultivos de un tipo especifico y los empaqueta.
        
        Args:
            tipo_cultivo: Tipo de cultivo a cosechar (Class)
            
        Returns:
            Paquete[T]: Paquete generico con los cultivos cosechados
        """
        cultivos_cosechados: List[T] = []
        
        print(f"COSECHANDO {tipo_cultivo.__name__} de todas las fincas...")
        
        for registro in self._fincas.values():
            plantacion = registro.get_plantacion()
            cultivos = plantacion.get_cultivos()
            
            # Filtrar cultivos del tipo especificado
            cultivos_tipo = [c for c in cultivos if isinstance(c, tipo_cultivo)]
            cultivos_cosechados.extend(cultivos_tipo)
            
            # Remover de la plantacion
            cultivos_restantes = [c for c in cultivos if not isinstance(c, tipo_cultivo)]
            # En una implementacion real, necesitariamos un metodo para reemplazar la lista
            
            if cultivos_tipo:
                print(f"  - {registro.get_propietario()}: {len(cultivos_tipo)} {tipo_cultivo.__name__}")
        
        # Crear paquete generico
        self._contador_paquetes += 1
        paquete = Paquete(
            id_paquete=self._contador_paquetes,
            tipo_cultivo=tipo_cultivo,
            cultivos=cultivos_cosechados
        )
        
        print(f"✅ Cosechados {len(cultivos_cosechados)} {tipo_cultivo.__name__} en total")
        
        return paquete
    
    def get_estadisticas(self) -> Dict:
        """Obtiene estadisticas del servicio de fincas."""
        return {
            "total_fincas": len(self._fincas),
            "fincas_por_propietario": {
                registro.get_propietario(): registro.get_id_padron()
                for registro in self._fincas.values()
            },
            "total_paquetes_generados": self._contador_paquetes
        }
    
    def __str__(self) -> str:
        return f"FincasService(fincas={len(self._fincas)}, paquetes={self._contador_paquetes})"

# ==============================================================================
# ARCHIVO 61/67: paquete.py
# Directorio: servicios\negocio
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\negocio\paquete.py
# ==============================================================================

from typing import Generic, TypeVar, List, Type
from python_forestacion.entidades.cultivos.cultivo import Cultivo

T = TypeVar('T', bound=Cultivo)

class Paquete(Generic[T]):
    """Paquete generico tipo-seguro para cultivos cosechados."""
    
    def __init__(
        self,
        id_paquete: int,
        tipo_cultivo: Type[T],
        cultivos: List[T]
    ):
        self._id_paquete = id_paquete
        self._tipo_cultivo = tipo_cultivo
        self._cultivos = cultivos
    
    def get_id_paquete(self) -> int:
        return self._id_paquete
    
    def get_tipo_cultivo(self) -> Type[T]:
        return self._tipo_cultivo
    
    def get_cultivos(self) -> List[T]:
        return self._cultivos.copy()  # Defensive copy
    
    def get_cantidad(self) -> int:
        return len(self._cultivos)
    
    def mostrar_contenido_caja(self) -> None:
        """Muestra el contenido del paquete en formato legible."""
        print(f"\nContenido de la caja:")
        print(f"  Tipo: {self._tipo_cultivo.__name__}")
        print(f"  Cantidad: {self.get_cantidad()}")
        print(f"  ID Paquete: {self._id_paquete}")
        
        if self._cultivos:
            print(f"  Detalle:")
            for i, cultivo in enumerate(self._cultivos[:5], 1):  # Mostrar primeros 5
                print(f"    {i}. {cultivo}")
            if len(self._cultivos) > 5:
                print(f"    ... y {len(self._cultivos) - 5} más")
        else:
            print(f"  ⚠️  Caja vacía")
    
    def __str__(self) -> str:
        return f"Paquete(id={self._id_paquete}, tipo={self._tipo_cultivo.__name__}, cantidad={len(self._cultivos)})"
    
    def __repr__(self) -> str:
        return self.__str__()


################################################################################
# DIRECTORIO: servicios\personal
################################################################################

# ==============================================================================
# ARCHIVO 62/67: __init__.py
# Directorio: servicios\personal
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\personal\__init__.py
# ==============================================================================

"""Servicios para gestion de personal."""

from python_forestacion.servicios.personal.trabajador_service import TrabajadorService

__all__ = ['TrabajadorService']

# ==============================================================================
# ARCHIVO 63/67: trabajador_service.py
# Directorio: servicios\personal
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\personal\trabajador_service.py
# ==============================================================================

from datetime import date
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.personal.trabajador import Trabajador
    from python_forestacion.entidades.personal.apto_medico import AptoMedico
    from python_forestacion.entidades.personal.herramienta import Herramienta

from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.tarea import Tarea

class TrabajadorService:
    """Servicio para operaciones relacionadas con Trabajador."""
    
    def __init__(self):
        pass
    
    def crear_trabajador(
        self,
        dni: int,
        nombre: str,
        tareas: List[Tarea] = None
    ) -> Trabajador:
        """
        Crea un nuevo trabajador con validaciones.
        
        Args:
            dni: DNI unico del trabajador
            nombre: Nombre completo
            tareas: Lista de tareas asignadas (puede estar vacia)
            
        Returns:
            Trabajador: Instancia creada
            
        Raises:
            ValueError: Si los datos no son validos
        """
        self._validar_datos_trabajador(dni, nombre)
        
        trabajador = Trabajador(
            dni=dni,
            nombre=nombre,
            tareas=tareas if tareas is not None else []
        )
        
        return trabajador
    
    def _validar_datos_trabajador(self, dni: int, nombre: str) -> None:
        """
        Valida los datos de entrada para crear un trabajador.
        
        Args:
            dni: Numero de DNI
            nombre: Nombre del trabajador
            
        Raises:
            ValueError: Si algun dato no es valido
        """
        # Validar DNI
        if not isinstance(dni, int):
            raise ValueError("El DNI debe ser un numero entero")
        
        if dni <= 0:
            raise ValueError("El DNI debe ser un numero positivo")
        
        # Validar nombre
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
    
    def asignar_apto_medico(
        self,
        trabajador: Trabajador,
        apto: bool,
        fecha_emision: date,
        observaciones: str = None
    ) -> AptoMedico:
        """
        Asigna un apto medico a un trabajador.
        
        Args:
            trabajador: Trabajador al que asignar el apto
            apto: Estado de aptitud (True/False)
            fecha_emision: Fecha de emision del apto
            observaciones: Observaciones medicas opcionales
            
        Returns:
            AptoMedico: Apto medico creado y asignado
        """
        apto_medico = AptoMedico(
            apto=apto,
            fecha_emision=fecha_emision,
            observaciones=observaciones
        )
        
        trabajador.set_apto_medico(apto_medico)
        
        return apto_medico
    
    @staticmethod
    def _obtener_id_tarea(tarea: Tarea) -> int:
        """
        Metodo estatico para obtener ID de tarea (sin lambda).
        
        Args:
            tarea: Tarea de la que obtener ID
            
        Returns:
            int: ID de la tarea
        """
        return tarea.get_id()
    
    def trabajar(
        self,
        trabajador: Trabajador,
        fecha: date,
        herramienta: 'Herramienta'
    ) -> bool:
        """
        Ejecuta las tareas asignadas a un trabajador.
        
        Args:
            trabajador: Trabajador que ejecuta las tareas
            fecha: Fecha para la que ejecutar tareas
            herramienta: Herramienta a utilizar
            
        Returns:
            bool: True si pudo trabajar, False si no tiene apto medico
        """
        # Verificar apto medico (US-015, US-016)
        if not trabajador.tiene_apto_medico_valido():
            print(f"⚠️  {trabajador.get_nombre()} no puede trabajar - sin apto medico valido")
            return False
        
        # Obtener tareas de la fecha especificada
        tareas_del_dia = [
            tarea for tarea in trabajador.get_tareas()
            if tarea.get_fecha_programada() == fecha and tarea.esta_pendiente()
        ]
        
        if not tareas_del_dia:
            print(f"ℹ️  {trabajador.get_nombre()} no tiene tareas pendientes para {fecha}")
            return True
        
        # Ordenar tareas por ID descendente (US-016) - CORREGIDO
        # Usar sorted con reverse=True para orden descendente
        tareas_ordenadas = sorted(
            tareas_del_dia, 
            key=self._obtener_id_tarea,  # Metodo estatico, no lambda
            reverse=True  # ✅ Esto debería dar [3, 2, 1]
        )
        
        # DEBUG: Mostrar el orden real
        ids_ordenados = [t.get_id() for t in tareas_ordenadas]
        print(f"   [DEBUG] Orden de tareas: {ids_ordenados}")
        
        # Ejecutar tareas
        print(f"👨‍🌾 {trabajador.get_nombre()} trabajando con {herramienta.get_nombre()}...")
        
        for tarea in tareas_ordenadas:
            print(f"   ✅ Realizando tarea {tarea.get_id()}: {tarea.get_descripcion()}")
            tarea.completar()
        
        print(f"   🎯 {len(tareas_ordenadas)} tareas completadas")
        return True
    
    def verificar_estado_trabajador(self, trabajador: Trabajador) -> dict:
        """
        Obtiene el estado completo de un trabajador.
        
        Args:
            trabajador: Trabajador a verificar
            
        Returns:
            dict: Estado del trabajador
        """
        tareas = trabajador.get_tareas()
        tareas_pendientes = [t for t in tareas if t.esta_pendiente()]
        tareas_completadas = [t for t in tareas if not t.esta_pendiente()]
        
        return {
            "dni": trabajador.get_dni(),
            "nombre": trabajador.get_nombre(),
            "tiene_apto": trabajador.tiene_apto_medico_valido(),
            "apto_medico": trabajador.get_apto_medico(),
            "total_tareas": len(tareas),
            "tareas_pendientes": len(tareas_pendientes),
            "tareas_completadas": len(tareas_completadas)
        }


################################################################################
# DIRECTORIO: servicios\terrenos
################################################################################

# ==============================================================================
# ARCHIVO 64/67: __init__.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\terrenos\__init__.py
# ==============================================================================

"""Servicios para gestion de terrenos."""

# ==============================================================================
# ARCHIVO 65/67: plantacion_service.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\terrenos\plantacion_service.py
# ==============================================================================

from typing import List, TYPE_CHECKING
from datetime import date

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion
    from python_forestacion.entidades.cultivos.cultivo import Cultivo

from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException
from python_forestacion.constantes import AGUA_MINIMA_RIEGO

class PlantacionService:
    """Servicio para operaciones relacionadas con Plantacion."""
    
    def __init__(self):
        self._registry = CultivoServiceRegistry.get_instance()
    
    def crear_plantacion(
        self,
        nombre: str,
        superficie: float,
        agua: int = 500  # Valor por defecto segun US-002
    ) -> Plantacion:
        """
        Crea una nueva plantacion con validaciones.
        
        Args:
            nombre: Nombre identificatorio unico
            superficie: Superficie maxima en metros cuadrados
            agua: Agua disponible inicial (500L por defecto)
            
        Returns:
            Plantacion: Instancia de Plantacion creada
            
        Raises:
            ValueError: Si los datos no son consistentes
        """
        self._validar_datos_plantacion(nombre, superficie, agua)
        
        plantacion = Plantacion(
            nombre=nombre,
            superficie=superficie,
            agua=agua
        )
        
        return plantacion
    
    def _validar_datos_plantacion(
        self,
        nombre: str,
        superficie: float,
        agua: int
    ) -> None:
        """
        Valida los datos de entrada para crear una plantacion.
        
        Args:
            nombre: Nombre de la plantacion
            superficie: Superficie en m²
            agua: Agua disponible en litros
            
        Raises:
            ValueError: Si algun dato no es valido
        """
        # Validar nombre
        if not isinstance(nombre, str):
            raise ValueError("El nombre debe ser una cadena de texto")
        
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
        
        # Validar superficie
        if not isinstance(superficie, (int, float)):
            raise ValueError("La superficie debe ser un numero")
        
        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")
        
        # Validar agua
        if not isinstance(agua, int):
            raise ValueError("El agua debe ser un numero entero")
        
        if agua < 0:
            raise ValueError("agua no puede ser negativa")
    
    def obtener_plantacion_desde_tierra(self, tierra) -> Plantacion:
        """
        Obtiene la plantacion asociada a un terreno.
        
        Args:
            tierra: Instancia de Tierra
            
        Returns:
            Plantacion: Plantacion asociada a la tierra
            
        Raises:
            ValueError: Si la tierra no tiene plantacion asociada
        """
        return tierra.get_finca()
    
    def controlar_superficie_ocupada(
        self,
        plantacion: Plantacion
    ) -> tuple[float, float]:
        """
        Controla la superficie ocupada vs disponible.
        
        Args:
            plantacion: Plantacion a verificar
            
        Returns:
            tuple: (superficie_ocupada, superficie_disponible)
        """
        cultivos = plantacion.get_cultivos()
        superficie_ocupada = sum(cultivo.get_superficie() for cultivo in cultivos)
        superficie_disponible = plantacion.get_superficie() - superficie_ocupada
        
        return superficie_ocupada, superficie_disponible
    
    def agregar_cultivo_a_plantacion(
        self,
        plantacion: Plantacion,
        cultivo: 'Cultivo'
    ) -> None:
        """
        Agrega un cultivo a la plantacion controlando superficie.
        
        Args:
            plantacion: Plantacion destino
            cultivo: Cultivo a agregar
            
        Raises:
            ValueError: Si no hay superficie disponible
        """
        superficie_cultivo = cultivo.get_superficie()
        superficie_ocupada, superficie_disponible = self.controlar_superficie_ocupada(plantacion)
        
        if superficie_cultivo > superficie_disponible:
            raise ValueError(
                f"Superficie insuficiente. Requerida: {superficie_cultivo}m², "
                f"Disponible: {superficie_disponible:.2f}m²"
            )
        
        # Usar el nuevo método para agregar cultivo
        plantacion.agregar_cultivo(cultivo)
    
    def plantar(
        self,
        plantacion: Plantacion,
        especie: str,
        cantidad: int
    ) -> List[Cultivo]:
        """
        Planta multiples cultivos de una especie especifica.
        
        Args:
            plantacion: Plantacion donde plantar
            especie: Tipo de cultivo ("Pino", "Olivo", "Lechuga", "Zanahoria")
            cantidad: Cantidad de cultivos a plantar
            
        Returns:
            List[Cultivo]: Lista de cultivos plantados
            
        Raises:
            ValueError: Si especie es desconocida
            SuperficieInsuficienteException: Si no hay superficie disponible
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        
        # Crear cultivos usando Factory Method
        cultivos_creados = []
        for _ in range(cantidad):
            cultivo = CultivoFactory.crear_cultivo(especie)
            cultivos_creados.append(cultivo)
        
        # Calcular superficie requerida
        superficie_requerida = sum(cultivo.get_superficie() for cultivo in cultivos_creados)
        
        # Verificar superficie disponible
        superficie_ocupada, superficie_disponible = self.controlar_superficie_ocupada(plantacion)
        
        if superficie_requerida > superficie_disponible:
            raise SuperficieInsuficienteException(
                user_message=f"No hay suficiente superficie para plantar {cantidad} {especie}(s)",
                technical_message=f"Superficie requerida: {superficie_requerida}m², Disponible: {superficie_disponible}m²",
                superficie_requerida=superficie_requerida,
                superficie_disponible=superficie_disponible
            )
        
        # Usar el nuevo método para agregar múltiples cultivos
        plantacion.agregar_cultivos(cultivos_creados)
        
        return cultivos_creados
    
    def obtener_cultivos_por_tipo(self, plantacion: Plantacion, especie: type) -> List[Cultivo]:
        """
        Obtiene todos los cultivos de un tipo especifico.
        
        Args:
            plantacion: Plantacion a buscar
            especie: Tipo de cultivo (class)
            
        Returns:
            List[Cultivo]: Cultivos del tipo especificado
        """
        return [cultivo for cultivo in plantacion.get_cultivos() if isinstance(cultivo, especie)]
    
    def set_agua_disponible(
        self,
        plantacion: Plantacion,
        agua: int
    ) -> None:
        """
        Establece el agua disponible con validacion.
        
        Args:
            plantacion: Plantacion a modificar
            agua: Nueva cantidad de agua
            
        Raises:
            ValueError: Si el agua es negativa
        """
        if agua < 0:
            raise ValueError("agua no puede ser negativa")
        plantacion.set_agua(agua)
    
    def get_estado_plantacion(self, plantacion: Plantacion) -> dict:
        """
        Obtiene el estado completo de la plantacion.
        
        Args:
            plantacion: Plantacion a consultar
            
        Returns:
            dict: Estado de la plantacion
        """
        superficie_ocupada, superficie_disponible = self.controlar_superficie_ocupada(plantacion)
        
        return {
            "nombre": plantacion.get_nombre(),
            "superficie_total": plantacion.get_superficie(),
            "superficie_ocupada": superficie_ocupada,
            "superficie_disponible": superficie_disponible,
            "agua_disponible": plantacion.get_agua(),
            "cantidad_cultivos": len(plantacion.get_cultivos()),
            "cantidad_trabajadores": len(plantacion.get_trabajadores())
        }
    
    def regar(
        self,
        plantacion: Plantacion,
        fecha: date = None,
        temperatura: float = 20.0,
        humedad: float = 50.0
    ) -> dict:
        """
        Riega todos los cultivos de una plantacion.
        
        Args:
            plantacion: Plantacion a regar
            fecha: Fecha para calculos estacionales
            temperatura: Temperatura ambiental
            humedad: Humedad ambiental
            
        Returns:
            dict: Resumen del riego
            
        Raises:
            AguaAgotadaException: Si no hay suficiente agua disponible
        """
        if fecha is None:
            fecha = date.today()
        
        # Verificar agua disponible
        agua_disponible = plantacion.get_agua()
        if agua_disponible < AGUA_MINIMA_RIEGO:
            raise AguaAgotadaException(
                user_message="No hay suficiente agua para regar la plantacion",
                technical_message=f"Agua disponible: {agua_disponible}L, Minimo requerido: {AGUA_MINIMA_RIEGO}L",
                agua_disponible=agua_disponible,
                agua_requerida=AGUA_MINIMA_RIEGO
            )
        
        # Consumir agua de la plantacion
        agua_consumida = AGUA_MINIMA_RIEGO
        plantacion.set_agua(agua_disponible - agua_consumida)
        
        # Distribuir agua a todos los cultivos
        cultivos = plantacion.get_cultivos()
        resumen = {
            "agua_consumida": agua_consumida,
            "cultivos_regados": len(cultivos),
            "agua_absorbida_total": 0,
            "detalle_por_tipo": {}
        }
        
        for cultivo in cultivos:
            # Absorber agua segun estrategia (Registry Pattern)
            agua_absorbida = self._registry.absorber_agua(cultivo, fecha, temperatura, humedad)
            resumen["agua_absorbida_total"] += agua_absorbida
            
            # Hacer crecer arboles si corresponde
            self._registry.hacer_crecer(cultivo)
            
            # Contabilizar por tipo
            tipo = cultivo.__class__.__name__
            if tipo not in resumen["detalle_por_tipo"]:
                resumen["detalle_por_tipo"][tipo] = {
                    "cantidad": 0,
                    "agua_absorbida": 0
                }
            resumen["detalle_por_tipo"][tipo]["cantidad"] += 1
            resumen["detalle_por_tipo"][tipo]["agua_absorbida"] += agua_absorbida
        
        return resumen
    
    def mostrar_datos_cultivos(self, plantacion: Plantacion) -> None:
        """
        Muestra los datos de todos los cultivos usando Registry Pattern.
        
        Args:
            plantacion: Plantacion cuyos cultivos mostrar
        """
        cultivos = plantacion.get_cultivos()
        
        if not cultivos:
            print("No hay cultivos en la plantacion")
            return
        
        print(f"\nListado de Cultivos plantados ({len(cultivos)} total)")
        print("_" * 50)
        
        for i, cultivo in enumerate(cultivos, 1):
            print(f"\n[{i}] ", end="")
            # Usar Registry para dispatch polimorfico
            print(cultivo)
            self._registry.mostrar_datos(cultivo)
            print("-" * 30)

# ==============================================================================
# ARCHIVO 66/67: registro_forestal_service.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\terrenos\registro_forestal_service.py
# ==============================================================================

import os
import pickle
from typing import TYPE_CHECKING

# Importaciones directas para ejecucion
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.persistencia_exception import PersistenciaException
from python_forestacion.constantes import DIRECTORIO_DATA, EXTENSION_DATA

if TYPE_CHECKING:
    # Solo para type checking
    from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal

class RegistroForestalService:
    """Servicio para operaciones relacionadas con RegistroForestal."""
    
    def __init__(self):
        pass
    
    def crear_registro_forestal(
        self,
        id_padron: int,
        tierra: Tierra,  
        plantacion: Plantacion,  
        propietario: str,
        avaluo: float
    ) -> RegistroForestal:  
        """
        Crea un registro forestal completo con validaciones.
        
        Args:
            id_padron: ID de padron unico
            tierra: Referencia a Tierra
            plantacion: Referencia a Plantacion
            propietario: Nombre del propietario
            avaluo: Avaluo fiscal decimal positivo
            
        Returns:
            RegistroForestal: Instancia creada
            
        Raises:
            ValueError: Si los datos no son consistentes
        """
        self._validar_datos_registro(id_padron, tierra, plantacion, propietario, avaluo)
        
        registro = RegistroForestal(
            id_padron=id_padron,
            tierra=tierra,
            plantacion=plantacion,
            propietario=propietario,
            avaluo=avaluo
        )
        
        return registro
    
    def _validar_datos_registro(
        self,
        id_padron: int,
        tierra: Tierra,  # ✅ CORREGIDO
        plantacion: Plantacion,  # ✅ CORREGIDO
        propietario: str,
        avaluo: float
    ) -> None:
        """
        Valida los datos de entrada para crear un registro.
        
        Args:
            id_padron: Numero de padron
            tierra: Instancia de Tierra
            plantacion: Instancia de Plantacion
            propietario: Nombre del propietario
            avaluo: Avaluo fiscal
            
        Raises:
            ValueError: Si algun dato no es valido
        """
        # Validar padron
        if not isinstance(id_padron, int) or id_padron <= 0:
            raise ValueError("El ID de padron debe ser un numero entero positivo")
        
        # Validar tierra
        if tierra is None:
            raise ValueError("La tierra no puede ser nula")
        
        # Validar plantacion
        if plantacion is None:
            raise ValueError("La plantacion no puede ser nula")
        
        # Validar propietario
        if not isinstance(propietario, str) or not propietario.strip():
            raise ValueError("El propietario no puede ser nulo o vacio")
        
        # Validar avaluo
        if not isinstance(avaluo, (int, float)) or avaluo <= 0:
            raise ValueError("El avaluo debe ser un numero decimal positivo")
    
    def mostrar_datos(self, registro: RegistroForestal) -> None:  # ✅ CORREGIDO
        """
        Muestra los datos del registro en consola con formato.
        
        Args:
            registro: RegistroForestal a mostrar
        """
        print("\nREGISTRO FORESTAL")
        print("=================")
        print(f"Padron:      {registro.get_id_padron()}")
        print(f"Propietario: {registro.get_propietario()}")
        print(f"Avaluo:      {registro.get_avaluo():,.2f}")
        print(f"Domicilio:   {registro.get_tierra().get_domicilio()}")
        print(f"Superficie:  {registro.get_tierra().get_superficie()} m²")
        
        # Cantidad de cultivos plantados
        cantidad_cultivos = len(registro.get_plantacion().get_cultivos())
        print(f"Cantidad de cultivos plantados: {cantidad_cultivos}")
    
    def persistir(self, registro: RegistroForestal) -> None:  # ✅ CORREGIDO
        """
        Persiste el registro forestal en disco.
        
        Args:
            registro: RegistroForestal a persistir
            
        Raises:
            PersistenciaException: Si ocurre error al guardar
        """
        try:
            # Crear directorio si no existe
            if not os.path.exists(DIRECTORIO_DATA):
                os.makedirs(DIRECTORIO_DATA)
            
            # Nombre de archivo: {propietario}.dat
            nombre_archivo = f"{registro.get_propietario()}{EXTENSION_DATA}"
            ruta_archivo = os.path.join(DIRECTORIO_DATA, nombre_archivo)
            
            # Serializar con Pickle
            with open(ruta_archivo, 'wb') as archivo:
                pickle.dump(registro, archivo)
            
            print(f"Registro de {registro.get_propietario()} persistido exitosamente en {ruta_archivo}")
            
        except Exception as e:
            raise PersistenciaException(
                user_message=f"Error al guardar registro de {registro.get_propietario()}",
                technical_message=str(e),
                nombre_archivo=nombre_archivo,
                tipo_operacion="ESCRITURA"
            )
    
    @staticmethod
    def leer_registro(propietario: str) -> RegistroForestal:  # ✅ CORREGIDO
        """
        Lee un registro forestal desde disco.
        
        Args:
            propietario: Nombre del propietario para buscar archivo
            
        Returns:
            RegistroForestal: Registro recuperado
            
        Raises:
            ValueError: Si propietario es nulo/vacio
            PersistenciaException: Si archivo no existe o esta corrupto
        """
        if not propietario or not propietario.strip():
            raise ValueError("El nombre del propietario no puede ser nulo o vacio")
        
        try:
            # Nombre de archivo: {propietario}.dat
            nombre_archivo = f"{propietario}{EXTENSION_DATA}"
            ruta_archivo = os.path.join(DIRECTORIO_DATA, nombre_archivo)
            
            # Verificar que archivo existe
            if not os.path.exists(ruta_archivo):
                raise PersistenciaException(
                    user_message=f"Registro de {propietario} no encontrado",
                    technical_message=f"Archivo no existe: {ruta_archivo}",
                    nombre_archivo=nombre_archivo,
                    tipo_operacion="LECTURA"
                )
            
            # Deserializar con Pickle
            with open(ruta_archivo, 'rb') as archivo:
                registro = pickle.load(archivo)
            
            print(f"Registro de {propietario} recuperado exitosamente desde {ruta_archivo}")
            return registro
            
        except PersistenciaException:
            raise  # Re-lanzar excepciones especificas
        except Exception as e:
            raise PersistenciaException(
                user_message=f"Error al leer registro de {propietario}",
                technical_message=str(e),
                nombre_archivo=nombre_archivo,
                tipo_operacion="LECTURA"
            )

# ==============================================================================
# ARCHIVO 67/67: tierra_service.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\terrenos\tierra_service.py
# ==============================================================================

from typing import TYPE_CHECKING

# Importaciones directas (sin TYPE_CHECKING)
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.constantes import (
    PADRON_CATASTRAL_MINIMO,
    SUPERFICIE_MINIMA,
    AGUA_INICIAL_PLANTACION
)

if TYPE_CHECKING:
    # Solo para type checking, no para ejecucion
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion

class TierraService:
    """Servicio para operaciones relacionadas con Tierra."""
    
    def __init__(self):
        pass
    
    def crear_tierra(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str
    ) -> Tierra:  # Usar la clase real, no string
        """
        Crea una nueva tierra con validaciones.
        
        Args:
            id_padron_catastral: Numero entero positivo unico
            superficie: Superficie en metros cuadrados (mayor a 0)
            domicilio: Domicilio de ubicacion
            
        Returns:
            Tierra: Instancia de Tierra creada
            
        Raises:
            ValueError: Si los datos no son consistentes
        """
        self._validar_datos_tierra(id_padron_catastral, superficie, domicilio)
        
        tierra = Tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio
        )
        
        return tierra
    
    def crear_tierra_con_plantacion(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str,
        nombre_plantacion: str
    ) -> Tierra:  # Usar la clase real, no string
        """
        Crea una tierra con su plantacion asociada.
        
        Args:
            id_padron_catastral: Numero entero positivo unico
            superficie: Superficie en metros cuadrados
            domicilio: Domicilio de ubicacion
            nombre_plantacion: Nombre identificatorio de la plantacion
            
        Returns:
            Tierra: Instancia de Tierra con Plantacion asociada
        """
        # Crear tierra
        tierra = self.crear_tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio
        )
        
        # Crear plantacion
        plantacion = Plantacion(
            nombre=nombre_plantacion,
            superficie=superficie,  # Hereda superficie maxima
            agua=AGUA_INICIAL_PLANTACION
        )
        
        # Asociar tierra y plantacion
        tierra.set_finca(plantacion)
        
        return tierra
    
    def _validar_datos_tierra(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str
    ) -> None:
        """
        Valida los datos de entrada para crear una tierra.
        
        Args:
            id_padron_catastral: Numero de padron
            superficie: Superficie en m²
            domicilio: Domicilio de ubicacion
            
        Raises:
            ValueError: Si algun dato no es valido
        """
        # Validar padron catastral
        if not isinstance(id_padron_catastral, int):
            raise ValueError("El padron catastral debe ser un numero entero")
        
        if id_padron_catastral < PADRON_CATASTRAL_MINIMO:
            raise ValueError("El padron catastral debe ser un numero positivo")
        
        # Validar superficie
        if not isinstance(superficie, (int, float)):
            raise ValueError("La superficie debe ser un numero")
        
        if superficie <= SUPERFICIE_MINIMA:
            raise ValueError("superficie debe ser mayor a cero")
        
        # Validar domicilio
        if not isinstance(domicilio, str):
            raise ValueError("El domicilio debe ser una cadena de texto")
        
        if not domicilio.strip():
            raise ValueError("El domicilio no puede estar vacio")
    
    def modificar_tierra(
        self,
        tierra: Tierra,  # Usar la clase real, no string
        nueva_superficie: float = None,
        nuevo_domicilio: str = None
    ) -> Tierra:  # Usar la clase real, no string
        """
        Modifica una tierra existente.
        
        Args:
            tierra: Tierra a modificar
            nueva_superficie: Nueva superficie (opcional)
            nuevo_domicilio: Nuevo domicilio (opcional)
            
        Returns:
            Tierra: Tierra modificada
        """
        if nueva_superficie is not None:
            tierra.set_superficie(nueva_superficie)
        
        if nuevo_domicilio is not None:
            tierra.set_domicilio(nuevo_domicilio)
        
        return tierra


################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 67
# Generado: 2025-10-21 22:21:35
################################################################################
