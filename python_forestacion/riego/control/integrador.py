"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\control
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\control\__init__.py
# ================================================================================

"""Controladores para el sistema de riego."""

from python_forestacion.riego.control.control_riego_task import ControlRiegoTask

__all__ = ['ControlRiegoTask']

# ================================================================================
# ARCHIVO 2/2: control_riego_task.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\riego\control\control_riego_task.py
# ================================================================================

import threading
import time
from python_forestacion.patrones.observer.observer import Observer
from python_forestacion.constantes import (
    INTERVALO_CONTROL_RIEGO,
    TEMP_MIN_RIEGO,
    TEMP_MAX_RIEGO,
    HUMEDAD_MAX_RIEGO
)

import threading
import time
from typing import Optional
from python_forestacion.patrones.observer.observer import Observer
from python_forestacion.constantes import (
    INTERVALO_CONTROL_RIEGO,
    TEMP_MIN_RIEGO,
    TEMP_MAX_RIEGO,
    HUMEDAD_MAX_RIEGO
)

class ControlRiegoTask(threading.Thread, Observer[float]):
    """Controlador que observa sensores y riega automaticamente."""
    
    def __init__(
        self,
        sensor_temperatura,
        sensor_humedad,
        plantacion,
        plantacion_service
    ):
        threading.Thread.__init__(self)
        Observer.__init__(self)
        
        self._sensor_temperatura = sensor_temperatura
        self._sensor_humedad = sensor_humedad
        self._plantacion = plantacion
        self._plantacion_service = plantacion_service
        
        self._detenido = threading.Event()
        self.daemon = True  # Thread daemon
        
        # Estado actual
        self._ultima_temperatura: Optional[float] = None
        self._ultima_humedad: Optional[float] = None
        self._riegos_realizados = 0
        
        # Registrar este controlador como observador de los sensores
        self._sensor_temperatura.agregar_observador(self)
        self._sensor_humedad.agregar_observador(self)
        
        # Identificar de qué sensor vienen los datos
        self._sensor_temperatura_id = id(sensor_temperatura)
        self._sensor_humedad_id = id(sensor_humedad)
    
    def run(self) -> None:
        """Bucle principal del controlador de riego."""
        print("[ControlRiego] Iniciando controlador de riego automatico...")
        print(f"[ControlRiego] Observando sensor temperatura (id: {self._sensor_temperatura_id})")
        print(f"[ControlRiego] Observando sensor humedad (id: {self._sensor_humedad_id})")
        
        while not self._detenido.is_set():
            try:
                # Evaluar condiciones cada 2.5 segundos
                self._evaluar_condiciones_riego()
                time.sleep(INTERVALO_CONTROL_RIEGO)
                
            except Exception as e:
                print(f"[ControlRiego] Error en controlador: {e}")
    
    def actualizar(self, evento: float) -> None:
        """
        Método llamado cuando los sensores notifican nuevas lecturas.
        Distingue entre temperatura y humedad por el ID del sensor.
        
        Args:
            evento: Valor de temperatura o humedad
        """
        # Obtener el ID del thread actual (que sería el sensor que está notificando)
        import threading
        current_thread = threading.current_thread()
        
        # Determinar de qué sensor viene el dato
        if id(current_thread) == self._sensor_temperatura_id:
            self._ultima_temperatura = evento
            print(f"[ControlRiego] 📡 Temperatura actualizada: {evento}°C")
        elif id(current_thread) == self._sensor_humedad_id:
            self._ultima_humedad = evento
            print(f"[ControlRiego] 📡 Humedad actualizada: {evento}%")
        else:
            print(f"[ControlRiego] ⚠️  Evento de sensor desconocido: {evento}")
    
    def _evaluar_condiciones_riego(self) -> None:
        """Evalua las condiciones ambientales y decide si regar."""
        if self._ultima_temperatura is None or self._ultima_humedad is None:
            # Esperar hasta tener ambos datos
            if self._ultima_temperatura is None:
                print("[ControlRiego] ⏳ Esperando datos de temperatura...")
            if self._ultima_humedad is None:
                print("[ControlRiego] ⏳ Esperando datos de humedad...")
            return
        
        # Mostrar condiciones actuales
        condiciones_info = f"T: {self._ultima_temperatura}°C, H: {self._ultima_humedad}%"
        
        # Verificar condiciones para riego
        temp_ok = TEMP_MIN_RIEGO <= self._ultima_temperatura <= TEMP_MAX_RIEGO
        humedad_ok = self._ultima_humedad < HUMEDAD_MAX_RIEGO
        condiciones_cumplidas = temp_ok and humedad_ok
        
        if condiciones_cumplidas:
            print(f"[ControlRiego] ✅ Condiciones optimas - {condiciones_info}")
            self._realizar_riego_automatico()
        else:
            # Mostrar por qué no se riega
            if not temp_ok:
                print(f"[ControlRiego] ❌ Temperatura fuera de rango - {condiciones_info}")
            elif not humedad_ok:
                print(f"[ControlRiego] ❌ Humedad muy alta - {condiciones_info}")
    
    def _realizar_riego_automatico(self) -> None:
        """Realiza el riego automatico de la plantacion."""
        try:
            print(f"[ControlRiego] 💧 Iniciando riego automatico...")
            
            # Realizar riego
            resumen = self._plantacion_service.regar(self._plantacion)
            
            self._riegos_realizados += 1
            print(f"[ControlRiego] ✅ Riego #{self._riegos_realizados} completado exitosamente")
            print(f"[ControlRiego]   Agua consumida: {resumen['agua_consumida']}L")
            print(f"[ControlRiego]   Cultivos regados: {resumen['cultivos_regados']}")
            print(f"[ControlRiego]   Agua absorbida total: {resumen['agua_absorbida_total']}L")
            
            # Mostrar detalle por tipo
            for tipo, datos in resumen['detalle_por_tipo'].items():
                print(f"[ControlRiego]   - {tipo}: {datos['cantidad']} cultivos, {datos['agua_absorbida']}L absorbida")
            
        except Exception as e:
            print(f"[ControlRiego] ❌ Error en riego automatico: {e}")
    
    def detener(self) -> None:
        """Solicita la detencion del thread."""
        self._detenido.set()
        print("[ControlRiego] 🛑 Deteniendo controlador de riego...")
        
        # Desregistrarse de los sensores
        if hasattr(self._sensor_temperatura, 'eliminar_observador'):
            self._sensor_temperatura.eliminar_observador(self)
        if hasattr(self._sensor_humedad, 'eliminar_observador'):
            self._sensor_humedad.eliminar_observador(self)
    
    def get_estadisticas(self) -> dict:
        """Obtiene estadisticas del controlador."""
        return {
            "riegos_realizados": self._riegos_realizados,
            "ultima_temperatura": self._ultima_temperatura,
            "ultima_humedad": self._ultima_humedad,
            "condiciones_actuales": self._obtener_condiciones_actuales(),
            "observando_sensores": {
                "temperatura": self._sensor_temperatura_id,
                "humedad": self._sensor_humedad_id
            }
        }
    
    def _obtener_condiciones_actuales(self) -> str:
        """Obtiene descripcion de las condiciones actuales."""
        if self._ultima_temperatura is None or self._ultima_humedad is None:
            return "Esperando datos de sensores..."
        
        temp_ok = TEMP_MIN_RIEGO <= self._ultima_temperatura <= TEMP_MAX_RIEGO
        humedad_ok = self._ultima_humedad < HUMEDAD_MAX_RIEGO
        
        if temp_ok and humedad_ok:
            return f"Óptimas para riego (T: {self._ultima_temperatura}°C, H: {self._ultima_humedad}%)"
        elif not temp_ok:
            return f"Temperatura fuera de rango (T: {self._ultima_temperatura}°C, H: {self._ultima_humedad}%)"
        else:
            return f"Humedad muy alta (T: {self._ultima_temperatura}°C, H: {self._ultima_humedad}%)"
    
    def __str__(self) -> str:
        stats = self.get_estadisticas()
        return f"ControlRiegoTask(riegos={stats['riegos_realizados']}, estado={stats['condiciones_actuales']})" 

