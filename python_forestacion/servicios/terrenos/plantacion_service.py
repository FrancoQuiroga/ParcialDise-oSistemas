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