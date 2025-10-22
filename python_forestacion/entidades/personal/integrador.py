"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 5
"""

# ================================================================================
# ARCHIVO 1/5: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal\__init__.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 2/5: apto_medico.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal\apto_medico.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/5: herramienta.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal\herramienta.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/5: tarea.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal\tarea.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 5/5: trabajador.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\entidades\personal\trabajador.py
# ================================================================================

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

