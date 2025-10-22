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