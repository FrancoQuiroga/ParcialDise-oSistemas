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