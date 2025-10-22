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