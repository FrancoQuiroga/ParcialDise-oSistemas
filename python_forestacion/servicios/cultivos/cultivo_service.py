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