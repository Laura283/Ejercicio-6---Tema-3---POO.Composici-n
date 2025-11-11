# Clase Caja

class Caja:
    def __init__(self, codigo: str, peso_kg: float, descripcion_carga: str, largo: float, ancho: float, altura: float):
        self.codigo = codigo
        self.peso_kg = peso_kg
        self.descripcion_carga = descripcion_carga
        self.largo = largo
        self.ancho = ancho
        self.altura = altura

    def __str__(self):
        return (f"Caja {self.codigo}:\n"
                f"  Descripción: {self.descripcion_carga}\n"
                f"  Peso: {self.peso_kg} kg\n"
                f"  Dimensiones: {self.largo}x{self.ancho}x{self.altura} m")


# Clase Camion

class Camion:
    def __init__(self, matricula: str, conductor: str, capacidad_kg: float,
                 descripcion_carga: str, rumbo: int, velocidad: int):
        self.matricula = matricula
        self.conductor = conductor
        self.capacidad_kg = capacidad_kg
        self.descripcion_carga = descripcion_carga
        self.rumbo = rumbo
        self.velocidad = velocidad
        self.cajas = []

    def peso_total(self) -> float:
        """Devuelve el peso total de las cajas cargadas."""
        return sum(caja.peso_kg for caja in self.cajas)

    def add_caja(self, caja: Caja):
        """Añade una caja si no supera la capacidad máxima del camión."""
        if self.peso_total() + caja.peso_kg <= self.capacidad_kg:
            self.cajas.append(caja)
        else:
            print(f"No se puede añadir la caja {caja.codigo}: "
                  f"supera la capacidad máxima ({self.capacidad_kg} kg).")

    def setVelocidad(self, nueva_velocidad: int):
        self.velocidad = nueva_velocidad

    def setRumbo(self, nuevo_rumbo: int):
        if 1 <= nuevo_rumbo <= 359:
            self.rumbo = nuevo_rumbo
        else:
            print("El rumbo debe estar entre 1 y 359 grados.")

    def claxon(self):
        print(f"Camión {self.matricula}: ¡piiiiiii!")

    def __str__(self):
        info_cajas = "\n".join(str(caja) for caja in self.cajas)
        return (f"\n=== Camión {self.matricula} ===\n"
                f"Conductor: {self.conductor}\n"
                f"Capacidad máxima: {self.capacidad_kg} kg\n"
                f"Descripción de carga: {self.descripcion_carga}\n"
                f"Rumbo: {self.rumbo}°\n"
                f"Velocidad: {self.velocidad} km/h\n"
                f"Número de cajas: {len(self.cajas)}\n"
                f"Peso total de cajas: {self.peso_total():.2f} kg\n"
                f"--- Cajas ---\n{info_cajas if info_cajas else 'Sin cajas'}")


# Programa principal

if __name__ == "__main__":
    camion1 = Camion("ABC123", "Juan Pérez", 1000.0, "Electrodomésticos", 90, 80)
    camion2 = Camion("XYZ789", "María López", 1500.0, "Ropa y textiles", 180, 70)

    cajas_camion1 = [
        Caja("C1", 100.0, "Televisores", 1.0, 0.8, 0.6),
        Caja("C2", 200.0, "Lavadoras", 1.2, 1.0, 1.0),
        Caja("C3", 150.0, "Microondas", 0.8, 0.8, 0.5)
    ]
    cajas_camion2 = [
        Caja("C4", 250.0, "Camisas", 1.5, 1.0, 0.8),
        Caja("C5", 300.0, "Pantalones", 1.2, 1.0, 1.0),
        Caja("C6", 200.0, "Chaquetas", 1.0, 0.8, 0.6)
    ]

    for caja in cajas_camion1:
        camion1.add_caja(caja)
    for caja in cajas_camion2:
        camion2.add_caja(caja)

    print("\n--- ESTADO INICIAL ---")
    print(camion1)
    print(camion2)

    camion1.add_caja(Caja("C7", 300.0, "Aires acondicionados", 1.5, 1.2, 1.0))
    camion1.add_caja(Caja("C8", 250.0, "Refrigeradores", 1.8, 1.0, 1.2))

    camion2.add_caja(Caja("C9", 200.0, "Bufandas", 1.0, 0.5, 0.4))
    camion2.add_caja(Caja("C10", 250.0, "Guantes", 1.0, 0.8, 0.6))
    camion2.add_caja(Caja("C11", 300.0, "Abrigos", 1.5, 1.2, 1.0))

    camion1.setVelocidad(90)
    camion1.setRumbo(120)

    camion2.setVelocidad(85)
    camion2.setRumbo(200)

    camion2.claxon()

    print("\n--- ESTADO FINAL ---")
    print(camion1)
    print(camion2)
