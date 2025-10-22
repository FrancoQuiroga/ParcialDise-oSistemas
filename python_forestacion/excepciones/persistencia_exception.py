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