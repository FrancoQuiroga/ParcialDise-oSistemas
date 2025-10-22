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