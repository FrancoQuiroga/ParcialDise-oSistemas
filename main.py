#!/usr/bin/env python3
"""
SISTEMA DE GESTION FORESTAL - DEMOSTRACION COMPLETA
Implementa multiples patrones de diseño segun rubricas.
"""

import time
import os
from datetime import date
from typing import List

# ===== IMPORTS DEL SISTEMA =====
from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.terrenos.registro_forestal_service import RegistroForestalService
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService
from python_forestacion.servicios.negocio.fincas_service import FincasService
from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry

# Entidades
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.herramienta import Herramienta

# Patrones
from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory

# Riego automatizado
from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control.control_riego_task import ControlRiegoTask

# Constantes
from python_forestacion.constantes import THREAD_JOIN_TIMEOUT

def main():
    """Funcion principal que demuestra todos los patrones implementados."""
    
    print("=" * 70)
    print("         SISTEMA DE GESTION FORESTAL - PATRONES DE DISEÑO")
    print("=" * 70)
    
    try:
        # ===== SECCION 1: PATRON SINGLETON =====
        print("\n" + "-" * 50)
        print("  PATRON SINGLETON: Inicializando servicios")
        print("-" * 50)
        
        # Verificar Singleton
        registry1 = CultivoServiceRegistry()
        registry2 = CultivoServiceRegistry()
        registry3 = CultivoServiceRegistry.get_instance()
        
        if registry1 is registry2 and registry2 is registry3:
            print("[OK] ✅ Singleton funcionando: Todas las instancias son iguales")
            print(f"     Instancia: {id(registry1)}")
            print(f"     Handlers registrados: {registry1.get_cantidad_handlers()}")
        else:
            print("[ERROR] ❌ Singleton fallando: Instancias diferentes")
            return
        
        # ===== SECCION 2: GESTION DE TERRENOS =====
        print("\n" + "-" * 50)
        print("  1. CREANDO TIERRA Y PLANTACION")
        print("-" * 50)
        
        # US-001 y US-002: Crear terreno con plantacion
        tierra_service = TierraService()
        terreno = tierra_service.crear_tierra_con_plantacion(
            id_padron_catastral=1,
            superficie=10000.0,
            domicilio="Agrelo, Mendoza",
            nombre_plantacion="Finca del Madero"
        )
        
        print(f"[OK] Tierra creada: Padron {terreno.get_id_padron_catastral()}")
        print(f"     Domicilio: {terreno.get_domicilio()}")
        print(f"     Superficie: {terreno.get_superficie()} m²")
        
        # Obtener plantacion
        plantacion = terreno.get_finca()
        print(f"[OK] Plantacion creada: {plantacion.get_nombre()}")
        print(f"     Agua disponible: {plantacion.get_agua()}L")
        
        # ===== SECCION 3: PATRON FACTORY METHOD =====
        print("\n" + "-" * 50)
        print("  2. PATRON FACTORY: PLANTANDO CULTIVOS")
        print("-" * 50)
        
        plantacion_service = PlantacionService()
        
        # US-004 a US-007: Plantar diferentes cultivos usando Factory
        print("Plantando cultivos via Factory Method...")
        
        # Plantar pinos
        pinos_plantados = plantacion_service.plantar(plantacion, "Pino", 5)
        print(f"[OK] ✅ Plantados {len(pinos_plantados)} pinos")
        
        # Plantar olivos
        olivos_plantados = plantacion_service.plantar(plantacion, "Olivo", 3)
        print(f"[OK] ✅ Plantados {len(olivos_plantados)} olivos")
        
        # Plantar lechugas
        lechugas_plantadas = plantacion_service.plantar(plantacion, "Lechuga", 10)
        print(f"[OK] ✅ Plantadas {len(lechugas_plantadas)} lechugas")
        
        # Plantar zanahorias
        zanahorias_plantadas = plantacion_service.plantar(plantacion, "Zanahoria", 8)
        print(f"[OK] ✅ Plantadas {len(zanahorias_plantadas)} zanahorias")
        
        # Mostrar estado de la plantacion
        estado = plantacion_service.get_estado_plantacion(plantacion)
        print(f"\n📊 Estado de la plantacion:")
        print(f"   • Cultivos totales: {estado['cantidad_cultivos']}")
        print(f"   • Superficie ocupada: {estado['superficie_ocupada']:.2f} m²")
        print(f"   • Superficie disponible: {estado['superficie_disponible']:.2f} m²")
        print(f"   • Agua disponible: {estado['agua_disponible']}L")
        
        # ===== SECCION 4: PATRON STRATEGY Y REGISTRY =====
        print("\n" + "-" * 50)
        print("  3. PATRON STRATEGY & REGISTRY: REGANDO CULTIVOS")
        print("-" * 50)
        
        # US-008: Regar plantacion (usa Strategy y Registry internamente)
        print("Regando plantacion...")
        resumen_riego = plantacion_service.regar(plantacion)
        
        print(f"[OK] ✅ Riego completado:")
        print(f"     • Agua consumida: {resumen_riego['agua_consumida']}L")
        print(f"     • Cultivos regados: {resumen_riego['cultivos_regados']}")
        print(f"     • Agua absorbida total: {resumen_riego['agua_absorbida_total']}L")
        
        # Mostrar detalle por tipo usando Registry
        print(f"     • Detalle por tipo:")
        for tipo, datos in resumen_riego['detalle_por_tipo'].items():
            print(f"       - {tipo}: {datos['cantidad']} cultivos, {datos['agua_absorbida']}L")
        
        # ===== SECCION 5: GESTION DE PERSONAL =====
        print("\n" + "-" * 50)
        print("  4. GESTION DE PERSONAL: TRABAJADORES Y TAREAS")
        print("-" * 50)
        
        trabajador_service = TrabajadorService()
        
        # US-014: Crear trabajador con tareas
        tareas = [
            Tarea(1, date.today(), "Desmalezar zona norte"),
            Tarea(2, date.today(), "Abonar arboles"),
            Tarea(3, date.today(), "Marcar surcos para nuevas plantaciones")
        ]
        
        trabajador = Trabajador(
            dni=43888734,
            nombre="Juan Perez",
            tareas=tareas
        )
        
        print(f"[OK] ✅ Trabajador creado: {trabajador.get_nombre()}")
        print(f"     • DNI: {trabajador.get_dni()}")
        print(f"     • Tareas asignadas: {len(trabajador.get_tareas())}")
        
        # US-015: Asignar apto medico
        apto_medico = AptoMedico(
            apto=True,
            fecha_emision=date.today(),
            observaciones="Estado de salud: excelente"
        )
        trabajador.set_apto_medico(apto_medico)
        
        print(f"[OK] ✅ Apto medico asignado: {apto_medico.esta_apto()}")
        
        # US-017: Asignar trabajador a plantacion
        plantacion.set_trabajadores([trabajador])
        print(f"[OK] ✅ Trabajador asignado a plantacion")
        
        # US-016: Ejecutar tareas
        herramienta = Herramienta(1, "Pala", True)
        print("\nEjecutando tareas del trabajador...")
        puede_trabajar = trabajador_service.trabajar(trabajador, date.today(), herramienta)
        
        if puede_trabajar:
            print("[OK] ✅ Tareas ejecutadas exitosamente")
        else:
            print("[ERROR] ❌ No se pudieron ejecutar tareas")
        
        # ===== SECCION 6: PATRON OBSERVER =====
        print("\n" + "-" * 50)
        print("  5. PATRON OBSERVER: SISTEMA DE RIEGO AUTOMATIZADO")
        print("-" * 50)
        
        print("Iniciando sistema de riego automatizado...")
        
        # Crear sensores (Observable)
        tarea_temp = TemperaturaReaderTask()
        tarea_hum = HumedadReaderTask()
        
        # Crear controlador (Observer)
        tarea_control = ControlRiegoTask(
            sensor_temperatura=tarea_temp,
            sensor_humedad=tarea_hum,
            plantacion=plantacion,
            plantacion_service=plantacion_service
        )
        
        # Iniciar threads
        tarea_temp.start()
        tarea_hum.start()
        tarea_control.start()
        
        print("[OK] ✅ Sistema de riego iniciado")
        print("     • Sensor temperatura: ACTIVO")
        print("     • Sensor humedad: ACTIVO") 
        print("     • Controlador riego: ACTIVO")
        
        # Dejar funcionando por 15 segundos
        print("\n⏰ Sistema funcionando por 15 segundos...")
        for i in range(15):
            time.sleep(1)
            print(f"⏳ {15 - i} segundos restantes...", end='\r')
        
        print("\n\nDeteniendo sistema de riego...")
        
        # Detener threads
        tarea_temp.detener()
        tarea_hum.detener()
        tarea_control.detener()
        
        # Esperar finalizacion
        tarea_temp.join(timeout=THREAD_JOIN_TIMEOUT)
        tarea_hum.join(timeout=THREAD_JOIN_TIMEOUT)
        tarea_control.join(timeout=THREAD_JOIN_TIMEOUT)
        
        print("[OK] ✅ Sistema de riego detenido correctamente")
        
        # Mostrar estadisticas finales
        stats_control = tarea_control.get_estadisticas()
        print(f"     • Riegos realizados: {stats_control['riegos_realizados']}")
        print(f"     • Condiciones finales: {stats_control['condiciones_actuales']}")
        
        # ===== SECCION 7: OPERACIONES DE NEGOCIO =====
        print("\n" + "-" * 50)
        print("  6. OPERACIONES DE NEGOCIO: FINCAS Y COSECHA")
        print("-" * 50)
        
        # US-003: Crear registro forestal
        registro = RegistroForestal(
            id_padron=1,
            tierra=terreno,
            plantacion=plantacion,
            propietario="Juan Perez",
            avaluo=50309233.55
        )
        
        print(f"[OK] ✅ Registro forestal creado")
        print(f"     • Propietario: {registro.get_propietario()}")
        print(f"     • Avaluo: ${registro.get_avaluo():,.2f}")
        
        # US-018: Gestionar multiples fincas
        fincas_service = FincasService()
        fincas_service.add_finca(registro)
        print(f"[OK] ✅ Finca agregada al servicio centralizado")
        
        # US-019: Fumigar plantacion
        print("\nFumigando plantacion...")
        fincas_service.fumigar(id_padron=1, plaguicida="insecto organico")
        print("[OK] ✅ Fumigacion completada")
        
        # US-020: Cosechar y empaquetar
        print("\nCosechando lechugas...")
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        caja_lechugas = fincas_service.cosechar_y_empaquetar(Lechuga)
        caja_lechugas.mostrar_contenido_caja()
        
        # ===== SECCION 8: PERSISTENCIA =====
        print("\n" + "-" * 50)
        print("  7. PERSISTENCIA: GUARDANDO REGISTRO")
        print("-" * 50)
        
        registro_service = RegistroForestalService()
        
        # US-021: Persistir registro
        registro_service.persistir(registro)
        print("[OK] ✅ Registro persistido en disco")
        
        # US-022 y US-023: Recuperar y mostrar registro
        registro_recuperado = RegistroForestalService.leer_registro("Juan Perez")
        print("[OK] ✅ Registro recuperado desde disco")
        
        print("\n" + "=" * 70)
        print("              EJEMPLO COMPLETADO EXITOSAMENTE")
        print("=" * 70)
        print("  [OK] SINGLETON   - CultivoServiceRegistry (instancia unica)")
        print("  [OK] FACTORY     - Creacion de 4 tipos de cultivos")
        print("  [OK] OBSERVER    - Sistema de sensores y eventos")
        print("  [OK] STRATEGY    - Algoritmos de absorcion de agua")
        print("  [OK] REGISTRY    - Dispatch polimorfico sin isinstance()")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ ERROR CRITICO: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    # Crear directorio data si no existe
    os.makedirs("data", exist_ok=True)
    
    # Ejecutar sistema
    main()