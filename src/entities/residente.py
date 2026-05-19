class Residente:
    """
    Entidad de dominio que representa a un residente de la residencia.
    
    Atributos:
        id (str): Identificador único del residente
        nombre (str): Nombre completo del residente
        edad (int): Edad del residente
        habitacion (str): Número de habitación
    """
    
    def __init__(self, id: str, nombre: str, edad: int, habitacion: str):
        self.id = id
        self.nombre = nombre
        self.edad = edad
        self.habitacion = habitacion
        self._activo = True
    
    def es_activo(self) -> bool:
        """Verifica si el residente está activo en la residencia"""
        return self._activo
    
    def desactivar(self):
        """Desactiva al residente (egreso o fallecimiento)"""
        self._activo = False
    
    def __str__(self) -> str:
        return f"Residente(id={self.id}, nombre={self.nombre}, habitacion={self.habitacion})"
    
    def __repr__(self) -> str:
        return self.__str__()