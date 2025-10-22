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