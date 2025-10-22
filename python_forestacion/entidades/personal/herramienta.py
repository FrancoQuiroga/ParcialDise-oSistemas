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