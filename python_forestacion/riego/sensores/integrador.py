"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\sensores
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\sensores\__init__.py
# ================================================================================

"""Sensores ambientales para el sistema de riego."""

from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask

__all__ = [
    'TemperaturaReaderTask',
    'HumedadReaderTask'
]

# ================================================================================
# ARCHIVO 2/3: humedad_reader_task.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\sensores\humedad_reader_task.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/3: temperatura_reader_task.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\sensores\temperatura_reader_task.py
# ================================================================================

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

