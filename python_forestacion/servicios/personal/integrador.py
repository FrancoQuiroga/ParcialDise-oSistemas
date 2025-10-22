"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\personal
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\personal\__init__.py
# ================================================================================

"""Servicios para gestion de personal."""

from python_forestacion.servicios.personal.trabajador_service import TrabajadorService

__all__ = ['TrabajadorService']

# ================================================================================
# ARCHIVO 2/2: trabajador_service.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\personal\trabajador_service.py
# ================================================================================

from datetime import date
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.personal.trabajador import Trabajador
    from python_forestacion.entidades.personal.apto_medico import AptoMedico
    from python_forestacion.entidades.personal.herramienta import Herramienta

from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.tarea import Tarea

class TrabajadorService:
    """Servicio para operaciones relacionadas con Trabajador."""
    
    def __init__(self):
        pass
    
    def crear_trabajador(
        self,
        dni: int,
        nombre: str,
        tareas: List[Tarea] = None
    ) -> Trabajador:
        """
        Crea un nuevo trabajador con validaciones.
        
        Args:
            dni: DNI unico del trabajador
            nombre: Nombre completo
            tareas: Lista de tareas asignadas (puede estar vacia)
            
        Returns:
            Trabajador: Instancia creada
            
        Raises:
            ValueError: Si los datos no son validos
        """
        self._validar_datos_trabajador(dni, nombre)
        
        trabajador = Trabajador(
            dni=dni,
            nombre=nombre,
            tareas=tareas if tareas is not None else []
        )
        
        return trabajador
    
    def _validar_datos_trabajador(self, dni: int, nombre: str) -> None:
        """
        Valida los datos de entrada para crear un trabajador.
        
        Args:
            dni: Numero de DNI
            nombre: Nombre del trabajador
            
        Raises:
            ValueError: Si algun dato no es valido
        """
        # Validar DNI
        if not isinstance(dni, int):
            raise ValueError("El DNI debe ser un numero entero")
        
        if dni <= 0:
            raise ValueError("El DNI debe ser un numero positivo")
        
        # Validar nombre
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
    
    def asignar_apto_medico(
        self,
        trabajador: Trabajador,
        apto: bool,
        fecha_emision: date,
        observaciones: str = None
    ) -> AptoMedico:
        """
        Asigna un apto medico a un trabajador.
        
        Args:
            trabajador: Trabajador al que asignar el apto
            apto: Estado de aptitud (True/False)
            fecha_emision: Fecha de emision del apto
            observaciones: Observaciones medicas opcionales
            
        Returns:
            AptoMedico: Apto medico creado y asignado
        """
        apto_medico = AptoMedico(
            apto=apto,
            fecha_emision=fecha_emision,
            observaciones=observaciones
        )
        
        trabajador.set_apto_medico(apto_medico)
        
        return apto_medico
    
    @staticmethod
    def _obtener_id_tarea(tarea: Tarea) -> int:
        """
        Metodo estatico para obtener ID de tarea (sin lambda).
        
        Args:
            tarea: Tarea de la que obtener ID
            
        Returns:
            int: ID de la tarea
        """
        return tarea.get_id()
    
    def trabajar(
        self,
        trabajador: Trabajador,
        fecha: date,
        herramienta: 'Herramienta'
    ) -> bool:
        """
        Ejecuta las tareas asignadas a un trabajador.
        
        Args:
            trabajador: Trabajador que ejecuta las tareas
            fecha: Fecha para la que ejecutar tareas
            herramienta: Herramienta a utilizar
            
        Returns:
            bool: True si pudo trabajar, False si no tiene apto medico
        """
        # Verificar apto medico (US-015, US-016)
        if not trabajador.tiene_apto_medico_valido():
            print(f"⚠️  {trabajador.get_nombre()} no puede trabajar - sin apto medico valido")
            return False
        
        # Obtener tareas de la fecha especificada
        tareas_del_dia = [
            tarea for tarea in trabajador.get_tareas()
            if tarea.get_fecha_programada() == fecha and tarea.esta_pendiente()
        ]
        
        if not tareas_del_dia:
            print(f"ℹ️  {trabajador.get_nombre()} no tiene tareas pendientes para {fecha}")
            return True
        
        # Ordenar tareas por ID descendente (US-016) - CORREGIDO
        # Usar sorted con reverse=True para orden descendente
        tareas_ordenadas = sorted(
            tareas_del_dia, 
            key=self._obtener_id_tarea,  # Metodo estatico, no lambda
            reverse=True  # ✅ Esto debería dar [3, 2, 1]
        )
        
        # DEBUG: Mostrar el orden real
        ids_ordenados = [t.get_id() for t in tareas_ordenadas]
        print(f"   [DEBUG] Orden de tareas: {ids_ordenados}")
        
        # Ejecutar tareas
        print(f"👨‍🌾 {trabajador.get_nombre()} trabajando con {herramienta.get_nombre()}...")
        
        for tarea in tareas_ordenadas:
            print(f"   ✅ Realizando tarea {tarea.get_id()}: {tarea.get_descripcion()}")
            tarea.completar()
        
        print(f"   🎯 {len(tareas_ordenadas)} tareas completadas")
        return True
    
    def verificar_estado_trabajador(self, trabajador: Trabajador) -> dict:
        """
        Obtiene el estado completo de un trabajador.
        
        Args:
            trabajador: Trabajador a verificar
            
        Returns:
            dict: Estado del trabajador
        """
        tareas = trabajador.get_tareas()
        tareas_pendientes = [t for t in tareas if t.esta_pendiente()]
        tareas_completadas = [t for t in tareas if not t.esta_pendiente()]
        
        return {
            "dni": trabajador.get_dni(),
            "nombre": trabajador.get_nombre(),
            "tiene_apto": trabajador.tiene_apto_medico_valido(),
            "apto_medico": trabajador.get_apto_medico(),
            "total_tareas": len(tareas),
            "tareas_pendientes": len(tareas_pendientes),
            "tareas_completadas": len(tareas_completadas)
        }

