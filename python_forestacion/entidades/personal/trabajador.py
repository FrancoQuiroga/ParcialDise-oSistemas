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