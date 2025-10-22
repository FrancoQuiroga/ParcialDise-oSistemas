"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\terrenos
Fecha: 2025-10-21 22:21:35
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\terrenos\__init__.py
# ================================================================================

"""Servicios para gestion de terrenos."""

# ================================================================================
# ARCHIVO 2/4: plantacion_service.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\terrenos\plantacion_service.py
# ================================================================================

from typing import List, TYPE_CHECKING
from datetime import date

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion
    from python_forestacion.entidades.cultivos.cultivo import Cultivo

from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException
from python_forestacion.constantes import AGUA_MINIMA_RIEGO

class PlantacionService:
    """Servicio para operaciones relacionadas con Plantacion."""
    
    def __init__(self):
        self._registry = CultivoServiceRegistry.get_instance()
    
    def crear_plantacion(
        self,
        nombre: str,
        superficie: float,
        agua: int = 500  # Valor por defecto segun US-002
    ) -> Plantacion:
        """
        Crea una nueva plantacion con validaciones.
        
        Args:
            nombre: Nombre identificatorio unico
            superficie: Superficie maxima en metros cuadrados
            agua: Agua disponible inicial (500L por defecto)
            
        Returns:
            Plantacion: Instancia de Plantacion creada
            
        Raises:
            ValueError: Si los datos no son consistentes
        """
        self._validar_datos_plantacion(nombre, superficie, agua)
        
        plantacion = Plantacion(
            nombre=nombre,
            superficie=superficie,
            agua=agua
        )
        
        return plantacion
    
    def _validar_datos_plantacion(
        self,
        nombre: str,
        superficie: float,
        agua: int
    ) -> None:
        """
        Valida los datos de entrada para crear una plantacion.
        
        Args:
            nombre: Nombre de la plantacion
            superficie: Superficie en m²
            agua: Agua disponible en litros
            
        Raises:
            ValueError: Si algun dato no es valido
        """
        # Validar nombre
        if not isinstance(nombre, str):
            raise ValueError("El nombre debe ser una cadena de texto")
        
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
        
        # Validar superficie
        if not isinstance(superficie, (int, float)):
            raise ValueError("La superficie debe ser un numero")
        
        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")
        
        # Validar agua
        if not isinstance(agua, int):
            raise ValueError("El agua debe ser un numero entero")
        
        if agua < 0:
            raise ValueError("agua no puede ser negativa")
    
    def obtener_plantacion_desde_tierra(self, tierra) -> Plantacion:
        """
        Obtiene la plantacion asociada a un terreno.
        
        Args:
            tierra: Instancia de Tierra
            
        Returns:
            Plantacion: Plantacion asociada a la tierra
            
        Raises:
            ValueError: Si la tierra no tiene plantacion asociada
        """
        return tierra.get_finca()
    
    def controlar_superficie_ocupada(
        self,
        plantacion: Plantacion
    ) -> tuple[float, float]:
        """
        Controla la superficie ocupada vs disponible.
        
        Args:
            plantacion: Plantacion a verificar
            
        Returns:
            tuple: (superficie_ocupada, superficie_disponible)
        """
        cultivos = plantacion.get_cultivos()
        superficie_ocupada = sum(cultivo.get_superficie() for cultivo in cultivos)
        superficie_disponible = plantacion.get_superficie() - superficie_ocupada
        
        return superficie_ocupada, superficie_disponible
    
    def agregar_cultivo_a_plantacion(
        self,
        plantacion: Plantacion,
        cultivo: 'Cultivo'
    ) -> None:
        """
        Agrega un cultivo a la plantacion controlando superficie.
        
        Args:
            plantacion: Plantacion destino
            cultivo: Cultivo a agregar
            
        Raises:
            ValueError: Si no hay superficie disponible
        """
        superficie_cultivo = cultivo.get_superficie()
        superficie_ocupada, superficie_disponible = self.controlar_superficie_ocupada(plantacion)
        
        if superficie_cultivo > superficie_disponible:
            raise ValueError(
                f"Superficie insuficiente. Requerida: {superficie_cultivo}m², "
                f"Disponible: {superficie_disponible:.2f}m²"
            )
        
        # Usar el nuevo método para agregar cultivo
        plantacion.agregar_cultivo(cultivo)
    
    def plantar(
        self,
        plantacion: Plantacion,
        especie: str,
        cantidad: int
    ) -> List[Cultivo]:
        """
        Planta multiples cultivos de una especie especifica.
        
        Args:
            plantacion: Plantacion donde plantar
            especie: Tipo de cultivo ("Pino", "Olivo", "Lechuga", "Zanahoria")
            cantidad: Cantidad de cultivos a plantar
            
        Returns:
            List[Cultivo]: Lista de cultivos plantados
            
        Raises:
            ValueError: Si especie es desconocida
            SuperficieInsuficienteException: Si no hay superficie disponible
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        
        # Crear cultivos usando Factory Method
        cultivos_creados = []
        for _ in range(cantidad):
            cultivo = CultivoFactory.crear_cultivo(especie)
            cultivos_creados.append(cultivo)
        
        # Calcular superficie requerida
        superficie_requerida = sum(cultivo.get_superficie() for cultivo in cultivos_creados)
        
        # Verificar superficie disponible
        superficie_ocupada, superficie_disponible = self.controlar_superficie_ocupada(plantacion)
        
        if superficie_requerida > superficie_disponible:
            raise SuperficieInsuficienteException(
                user_message=f"No hay suficiente superficie para plantar {cantidad} {especie}(s)",
                technical_message=f"Superficie requerida: {superficie_requerida}m², Disponible: {superficie_disponible}m²",
                superficie_requerida=superficie_requerida,
                superficie_disponible=superficie_disponible
            )
        
        # Usar el nuevo método para agregar múltiples cultivos
        plantacion.agregar_cultivos(cultivos_creados)
        
        return cultivos_creados
    
    def obtener_cultivos_por_tipo(self, plantacion: Plantacion, especie: type) -> List[Cultivo]:
        """
        Obtiene todos los cultivos de un tipo especifico.
        
        Args:
            plantacion: Plantacion a buscar
            especie: Tipo de cultivo (class)
            
        Returns:
            List[Cultivo]: Cultivos del tipo especificado
        """
        return [cultivo for cultivo in plantacion.get_cultivos() if isinstance(cultivo, especie)]
    
    def set_agua_disponible(
        self,
        plantacion: Plantacion,
        agua: int
    ) -> None:
        """
        Establece el agua disponible con validacion.
        
        Args:
            plantacion: Plantacion a modificar
            agua: Nueva cantidad de agua
            
        Raises:
            ValueError: Si el agua es negativa
        """
        if agua < 0:
            raise ValueError("agua no puede ser negativa")
        plantacion.set_agua(agua)
    
    def get_estado_plantacion(self, plantacion: Plantacion) -> dict:
        """
        Obtiene el estado completo de la plantacion.
        
        Args:
            plantacion: Plantacion a consultar
            
        Returns:
            dict: Estado de la plantacion
        """
        superficie_ocupada, superficie_disponible = self.controlar_superficie_ocupada(plantacion)
        
        return {
            "nombre": plantacion.get_nombre(),
            "superficie_total": plantacion.get_superficie(),
            "superficie_ocupada": superficie_ocupada,
            "superficie_disponible": superficie_disponible,
            "agua_disponible": plantacion.get_agua(),
            "cantidad_cultivos": len(plantacion.get_cultivos()),
            "cantidad_trabajadores": len(plantacion.get_trabajadores())
        }
    
    def regar(
        self,
        plantacion: Plantacion,
        fecha: date = None,
        temperatura: float = 20.0,
        humedad: float = 50.0
    ) -> dict:
        """
        Riega todos los cultivos de una plantacion.
        
        Args:
            plantacion: Plantacion a regar
            fecha: Fecha para calculos estacionales
            temperatura: Temperatura ambiental
            humedad: Humedad ambiental
            
        Returns:
            dict: Resumen del riego
            
        Raises:
            AguaAgotadaException: Si no hay suficiente agua disponible
        """
        if fecha is None:
            fecha = date.today()
        
        # Verificar agua disponible
        agua_disponible = plantacion.get_agua()
        if agua_disponible < AGUA_MINIMA_RIEGO:
            raise AguaAgotadaException(
                user_message="No hay suficiente agua para regar la plantacion",
                technical_message=f"Agua disponible: {agua_disponible}L, Minimo requerido: {AGUA_MINIMA_RIEGO}L",
                agua_disponible=agua_disponible,
                agua_requerida=AGUA_MINIMA_RIEGO
            )
        
        # Consumir agua de la plantacion
        agua_consumida = AGUA_MINIMA_RIEGO
        plantacion.set_agua(agua_disponible - agua_consumida)
        
        # Distribuir agua a todos los cultivos
        cultivos = plantacion.get_cultivos()
        resumen = {
            "agua_consumida": agua_consumida,
            "cultivos_regados": len(cultivos),
            "agua_absorbida_total": 0,
            "detalle_por_tipo": {}
        }
        
        for cultivo in cultivos:
            # Absorber agua segun estrategia (Registry Pattern)
            agua_absorbida = self._registry.absorber_agua(cultivo, fecha, temperatura, humedad)
            resumen["agua_absorbida_total"] += agua_absorbida
            
            # Hacer crecer arboles si corresponde
            self._registry.hacer_crecer(cultivo)
            
            # Contabilizar por tipo
            tipo = cultivo.__class__.__name__
            if tipo not in resumen["detalle_por_tipo"]:
                resumen["detalle_por_tipo"][tipo] = {
                    "cantidad": 0,
                    "agua_absorbida": 0
                }
            resumen["detalle_por_tipo"][tipo]["cantidad"] += 1
            resumen["detalle_por_tipo"][tipo]["agua_absorbida"] += agua_absorbida
        
        return resumen
    
    def mostrar_datos_cultivos(self, plantacion: Plantacion) -> None:
        """
        Muestra los datos de todos los cultivos usando Registry Pattern.
        
        Args:
            plantacion: Plantacion cuyos cultivos mostrar
        """
        cultivos = plantacion.get_cultivos()
        
        if not cultivos:
            print("No hay cultivos en la plantacion")
            return
        
        print(f"\nListado de Cultivos plantados ({len(cultivos)} total)")
        print("_" * 50)
        
        for i, cultivo in enumerate(cultivos, 1):
            print(f"\n[{i}] ", end="")
            # Usar Registry para dispatch polimorfico
            print(cultivo)
            self._registry.mostrar_datos(cultivo)
            print("-" * 30)

# ================================================================================
# ARCHIVO 3/4: registro_forestal_service.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\terrenos\registro_forestal_service.py
# ================================================================================

import os
import pickle
from typing import TYPE_CHECKING

# Importaciones directas para ejecucion
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.persistencia_exception import PersistenciaException
from python_forestacion.constantes import DIRECTORIO_DATA, EXTENSION_DATA

if TYPE_CHECKING:
    # Solo para type checking
    from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal

class RegistroForestalService:
    """Servicio para operaciones relacionadas con RegistroForestal."""
    
    def __init__(self):
        pass
    
    def crear_registro_forestal(
        self,
        id_padron: int,
        tierra: Tierra,  
        plantacion: Plantacion,  
        propietario: str,
        avaluo: float
    ) -> RegistroForestal:  
        """
        Crea un registro forestal completo con validaciones.
        
        Args:
            id_padron: ID de padron unico
            tierra: Referencia a Tierra
            plantacion: Referencia a Plantacion
            propietario: Nombre del propietario
            avaluo: Avaluo fiscal decimal positivo
            
        Returns:
            RegistroForestal: Instancia creada
            
        Raises:
            ValueError: Si los datos no son consistentes
        """
        self._validar_datos_registro(id_padron, tierra, plantacion, propietario, avaluo)
        
        registro = RegistroForestal(
            id_padron=id_padron,
            tierra=tierra,
            plantacion=plantacion,
            propietario=propietario,
            avaluo=avaluo
        )
        
        return registro
    
    def _validar_datos_registro(
        self,
        id_padron: int,
        tierra: Tierra,  # ✅ CORREGIDO
        plantacion: Plantacion,  # ✅ CORREGIDO
        propietario: str,
        avaluo: float
    ) -> None:
        """
        Valida los datos de entrada para crear un registro.
        
        Args:
            id_padron: Numero de padron
            tierra: Instancia de Tierra
            plantacion: Instancia de Plantacion
            propietario: Nombre del propietario
            avaluo: Avaluo fiscal
            
        Raises:
            ValueError: Si algun dato no es valido
        """
        # Validar padron
        if not isinstance(id_padron, int) or id_padron <= 0:
            raise ValueError("El ID de padron debe ser un numero entero positivo")
        
        # Validar tierra
        if tierra is None:
            raise ValueError("La tierra no puede ser nula")
        
        # Validar plantacion
        if plantacion is None:
            raise ValueError("La plantacion no puede ser nula")
        
        # Validar propietario
        if not isinstance(propietario, str) or not propietario.strip():
            raise ValueError("El propietario no puede ser nulo o vacio")
        
        # Validar avaluo
        if not isinstance(avaluo, (int, float)) or avaluo <= 0:
            raise ValueError("El avaluo debe ser un numero decimal positivo")
    
    def mostrar_datos(self, registro: RegistroForestal) -> None:  # ✅ CORREGIDO
        """
        Muestra los datos del registro en consola con formato.
        
        Args:
            registro: RegistroForestal a mostrar
        """
        print("\nREGISTRO FORESTAL")
        print("=================")
        print(f"Padron:      {registro.get_id_padron()}")
        print(f"Propietario: {registro.get_propietario()}")
        print(f"Avaluo:      {registro.get_avaluo():,.2f}")
        print(f"Domicilio:   {registro.get_tierra().get_domicilio()}")
        print(f"Superficie:  {registro.get_tierra().get_superficie()} m²")
        
        # Cantidad de cultivos plantados
        cantidad_cultivos = len(registro.get_plantacion().get_cultivos())
        print(f"Cantidad de cultivos plantados: {cantidad_cultivos}")
    
    def persistir(self, registro: RegistroForestal) -> None:  # ✅ CORREGIDO
        """
        Persiste el registro forestal en disco.
        
        Args:
            registro: RegistroForestal a persistir
            
        Raises:
            PersistenciaException: Si ocurre error al guardar
        """
        try:
            # Crear directorio si no existe
            if not os.path.exists(DIRECTORIO_DATA):
                os.makedirs(DIRECTORIO_DATA)
            
            # Nombre de archivo: {propietario}.dat
            nombre_archivo = f"{registro.get_propietario()}{EXTENSION_DATA}"
            ruta_archivo = os.path.join(DIRECTORIO_DATA, nombre_archivo)
            
            # Serializar con Pickle
            with open(ruta_archivo, 'wb') as archivo:
                pickle.dump(registro, archivo)
            
            print(f"Registro de {registro.get_propietario()} persistido exitosamente en {ruta_archivo}")
            
        except Exception as e:
            raise PersistenciaException(
                user_message=f"Error al guardar registro de {registro.get_propietario()}",
                technical_message=str(e),
                nombre_archivo=nombre_archivo,
                tipo_operacion="ESCRITURA"
            )
    
    @staticmethod
    def leer_registro(propietario: str) -> RegistroForestal:  # ✅ CORREGIDO
        """
        Lee un registro forestal desde disco.
        
        Args:
            propietario: Nombre del propietario para buscar archivo
            
        Returns:
            RegistroForestal: Registro recuperado
            
        Raises:
            ValueError: Si propietario es nulo/vacio
            PersistenciaException: Si archivo no existe o esta corrupto
        """
        if not propietario or not propietario.strip():
            raise ValueError("El nombre del propietario no puede ser nulo o vacio")
        
        try:
            # Nombre de archivo: {propietario}.dat
            nombre_archivo = f"{propietario}{EXTENSION_DATA}"
            ruta_archivo = os.path.join(DIRECTORIO_DATA, nombre_archivo)
            
            # Verificar que archivo existe
            if not os.path.exists(ruta_archivo):
                raise PersistenciaException(
                    user_message=f"Registro de {propietario} no encontrado",
                    technical_message=f"Archivo no existe: {ruta_archivo}",
                    nombre_archivo=nombre_archivo,
                    tipo_operacion="LECTURA"
                )
            
            # Deserializar con Pickle
            with open(ruta_archivo, 'rb') as archivo:
                registro = pickle.load(archivo)
            
            print(f"Registro de {propietario} recuperado exitosamente desde {ruta_archivo}")
            return registro
            
        except PersistenciaException:
            raise  # Re-lanzar excepciones especificas
        except Exception as e:
            raise PersistenciaException(
                user_message=f"Error al leer registro de {propietario}",
                technical_message=str(e),
                nombre_archivo=nombre_archivo,
                tipo_operacion="LECTURA"
            )

# ================================================================================
# ARCHIVO 4/4: tierra_service.py
# Ruta: C:\Users\Admin\Documents\Facultad\ParcialDiseñoSistemas\python_forestacion\servicios\terrenos\tierra_service.py
# ================================================================================

from typing import TYPE_CHECKING

# Importaciones directas (sin TYPE_CHECKING)
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.constantes import (
    PADRON_CATASTRAL_MINIMO,
    SUPERFICIE_MINIMA,
    AGUA_INICIAL_PLANTACION
)

if TYPE_CHECKING:
    # Solo para type checking, no para ejecucion
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion

class TierraService:
    """Servicio para operaciones relacionadas con Tierra."""
    
    def __init__(self):
        pass
    
    def crear_tierra(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str
    ) -> Tierra:  # Usar la clase real, no string
        """
        Crea una nueva tierra con validaciones.
        
        Args:
            id_padron_catastral: Numero entero positivo unico
            superficie: Superficie en metros cuadrados (mayor a 0)
            domicilio: Domicilio de ubicacion
            
        Returns:
            Tierra: Instancia de Tierra creada
            
        Raises:
            ValueError: Si los datos no son consistentes
        """
        self._validar_datos_tierra(id_padron_catastral, superficie, domicilio)
        
        tierra = Tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio
        )
        
        return tierra
    
    def crear_tierra_con_plantacion(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str,
        nombre_plantacion: str
    ) -> Tierra:  # Usar la clase real, no string
        """
        Crea una tierra con su plantacion asociada.
        
        Args:
            id_padron_catastral: Numero entero positivo unico
            superficie: Superficie en metros cuadrados
            domicilio: Domicilio de ubicacion
            nombre_plantacion: Nombre identificatorio de la plantacion
            
        Returns:
            Tierra: Instancia de Tierra con Plantacion asociada
        """
        # Crear tierra
        tierra = self.crear_tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio
        )
        
        # Crear plantacion
        plantacion = Plantacion(
            nombre=nombre_plantacion,
            superficie=superficie,  # Hereda superficie maxima
            agua=AGUA_INICIAL_PLANTACION
        )
        
        # Asociar tierra y plantacion
        tierra.set_finca(plantacion)
        
        return tierra
    
    def _validar_datos_tierra(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str
    ) -> None:
        """
        Valida los datos de entrada para crear una tierra.
        
        Args:
            id_padron_catastral: Numero de padron
            superficie: Superficie en m²
            domicilio: Domicilio de ubicacion
            
        Raises:
            ValueError: Si algun dato no es valido
        """
        # Validar padron catastral
        if not isinstance(id_padron_catastral, int):
            raise ValueError("El padron catastral debe ser un numero entero")
        
        if id_padron_catastral < PADRON_CATASTRAL_MINIMO:
            raise ValueError("El padron catastral debe ser un numero positivo")
        
        # Validar superficie
        if not isinstance(superficie, (int, float)):
            raise ValueError("La superficie debe ser un numero")
        
        if superficie <= SUPERFICIE_MINIMA:
            raise ValueError("superficie debe ser mayor a cero")
        
        # Validar domicilio
        if not isinstance(domicilio, str):
            raise ValueError("El domicilio debe ser una cadena de texto")
        
        if not domicilio.strip():
            raise ValueError("El domicilio no puede estar vacio")
    
    def modificar_tierra(
        self,
        tierra: Tierra,  # Usar la clase real, no string
        nueva_superficie: float = None,
        nuevo_domicilio: str = None
    ) -> Tierra:  # Usar la clase real, no string
        """
        Modifica una tierra existente.
        
        Args:
            tierra: Tierra a modificar
            nueva_superficie: Nueva superficie (opcional)
            nuevo_domicilio: Nuevo domicilio (opcional)
            
        Returns:
            Tierra: Tierra modificada
        """
        if nueva_superficie is not None:
            tierra.set_superficie(nueva_superficie)
        
        if nuevo_domicilio is not None:
            tierra.set_domicilio(nuevo_domicilio)
        
        return tierra

