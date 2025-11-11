import tkinter as tk
from tkinter import ttk, messagebox
import pygame
from math import cos, sin, radians

class Caja:
    def __init__(self, codigo, peso_kg, descripcion_carga, largo, ancho, altura):
        self.codigo = codigo
        self.peso_kg = peso_kg
        self.descripcion_carga = descripcion_carga
        self.largo = largo
        self.ancho = ancho
        self.altura = altura

    def __str__(self):
        return f"Caja {self.codigo} - {self.descripcion_carga} ({self.peso_kg} kg)"


class Camion:
    def __init__(self, matricula, conductor, capacidad_kg, descripcion_carga, rumbo, velocidad):
        self.matricula = matricula
        self.conductor = conductor
        self.capacidad_kg = capacidad_kg
        self.descripcion_carga = descripcion_carga
        self.rumbo = rumbo
        self.velocidad = velocidad
        self.cajas = []
        self.x = 100
        self.y = 100

    def peso_total(self):
        return sum(c.peso_kg for c in self.cajas)

    def add_caja(self, caja):
        if self.peso_total() + caja.peso_kg <= self.capacidad_kg:
            self.cajas.append(caja)
        else:
            raise ValueError("Supera la capacidad máxima del camión.")

    def setVelocidad(self, v):
        self.velocidad = v

    def setRumbo(self, r):
        if 1 <= r <= 359:
            self.rumbo = r
        else:
            raise ValueError("El rumbo debe estar entre 1 y 359 grados.")

    def mover(self):
        """Mueve el camión según su rumbo y velocidad"""
        self.x += cos(radians(self.rumbo)) * self.velocidad * 0.1
        self.y += sin(radians(self.rumbo)) * self.velocidad * 0.1

    def __str__(self):
        return (f"Camión {self.matricula}\n"
                f"Conductor: {self.conductor}\n"
                f"Capacidad: {self.capacidad_kg} kg\n"
                f"Rumbo: {self.rumbo}°\n"
                f"Velocidad: {self.velocidad} km/h\n"
                f"Cajas: {len(self.cajas)}\n"
                f"Peso total: {self.peso_total():.1f} kg\n"
                f"Descripción: {self.descripcion_carga}")



class InterfazCamiones:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Camiones 🚚")

        # Inicializar pygame para sonido
        pygame.mixer.init()
        try:
            self.sonido_claxon = pygame.mixer.Sound("claxon.mp3")
        except Exception:
            self.sonido_claxon = None
            print("⚠️ No se encontró el archivo de sonido 'claxon.mp3'")

        self.camiones = []
        self.camion_activo = None

        self.crear_interfaz()

        self.actualizar_canvas()

    def crear_interfaz(self):
        frame_left = tk.Frame(self.root)
        frame_left.pack(side="left", fill="y", padx=10, pady=10)

        tk.Label(frame_left, text="Camiones:").pack()
        self.combo_camiones = ttk.Combobox(frame_left, state="readonly")
        self.combo_camiones.pack(pady=5)
        self.combo_camiones.bind("<<ComboboxSelected>>", self.seleccionar_camion)

        tk.Button(frame_left, text="Crear nuevo camión", command=self.crear_camion_popup).pack(pady=5)
        tk.Button(frame_left, text="Añadir caja", command=self.agregar_caja_popup).pack(pady=5)
        tk.Button(frame_left, text="Mostrar información", command=self.mostrar_info).pack(pady=5)
        tk.Button(frame_left, text="Tocar claxon", command=self.claxon).pack(pady=5)

        tk.Label(frame_left, text="Velocidad (km/h):").pack(pady=3)
        self.slider_velocidad = tk.Scale(frame_left, from_=0, to=120, orient="horizontal", command=self.cambiar_velocidad)
        self.slider_velocidad.pack()

        tk.Label(frame_left, text="Rumbo (°):").pack(pady=3)
        self.slider_rumbo = tk.Scale(frame_left, from_=1, to=359, orient="horizontal", command=self.cambiar_rumbo)
        self.slider_rumbo.pack()

        self.canvas = tk.Canvas(self.root, width=600, height=400, bg="lightblue")
        self.canvas.pack(side="right", padx=10, pady=10)

        c1 = Camion("ABC123", "Juan Pérez", 1000, "Electrodomésticos", 90, 50)
        c2 = Camion("XYZ789", "María López", 1200, "Ropa", 45, 40)
        self.camiones.extend([c1, c2])
        self.actualizar_selector()

    def actualizar_selector(self):
        self.combo_camiones["values"] = [c.matricula for c in self.camiones]
        if self.camiones and self.camion_activo is None:
            self.combo_camiones.current(0)
            self.camion_activo = self.camiones[0]

    def seleccionar_camion(self, event):
        seleccion = self.combo_camiones.get()
        for c in self.camiones:
            if c.matricula == seleccion:
                self.camion_activo = c
                self.slider_velocidad.set(c.velocidad)
                self.slider_rumbo.set(c.rumbo)
                break

    def crear_camion_popup(self):
        popup = tk.Toplevel(self.root)
        popup.title("Nuevo Camión")

        campos = ["Matrícula", "Conductor", "Capacidad (kg)", "Descripción", "Rumbo", "Velocidad"]
        entries = {}

        for campo in campos:
            tk.Label(popup, text=campo).pack()
            e = tk.Entry(popup)
            e.pack()
            entries[campo] = e

        def crear():
            try:
                nuevo = Camion(
                    entries["Matrícula"].get(),
                    entries["Conductor"].get(),
                    float(entries["Capacidad (kg)"].get()),
                    entries["Descripción"].get(),
                    int(entries["Rumbo"].get()),
                    int(entries["Velocidad"].get())
                )
                self.camiones.append(nuevo)
                self.actualizar_selector()
                popup.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo crear el camión: {e}")

        tk.Button(popup, text="Crear", command=crear).pack(pady=5)

    def agregar_caja_popup(self):
        if not self.camion_activo:
            messagebox.showinfo("Atención", "Primero selecciona un camión.")
            return

        popup = tk.Toplevel(self.root)
        popup.title("Añadir Caja")

        campos = ["Código", "Peso (kg)", "Descripción", "Largo", "Ancho", "Altura"]
        entries = {}

        for campo in campos:
            tk.Label(popup, text=campo).pack()
            e = tk.Entry(popup)
            e.pack()
            entries[campo] = e

        def agregar():
            try:
                caja = Caja(
                    entries["Código"].get(),
                    float(entries["Peso (kg)"].get()),
                    entries["Descripción"].get(),
                    float(entries["Largo"].get()),
                    float(entries["Ancho"].get()),
                    float(entries["Altura"].get())
                )
                self.camion_activo.add_caja(caja)
                popup.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo añadir la caja: {e}")

        tk.Button(popup, text="Añadir", command=agregar).pack(pady=5)

    def mostrar_info(self):
        if self.camion_activo:
            messagebox.showinfo("Información del Camión", str(self.camion_activo))
        else:
            messagebox.showinfo("Atención", "No hay camión seleccionado.")

    def claxon(self):
        if self.sonido_claxon:
            self.sonido_claxon.play()
        else:
            messagebox.showinfo("Claxon", "piiiiiii (sin sonido)")

    def cambiar_velocidad(self, val):
        if self.camion_activo:
            self.camion_activo.setVelocidad(int(val))

    def cambiar_rumbo(self, val):
        if self.camion_activo:
            self.camion_activo.setRumbo(int(val))

    def actualizar_canvas(self):
        """Actualiza el movimiento de los camiones"""
        self.canvas.delete("all")

        for c in self.camiones:
            c.mover()
            color = "red" if c == self.camion_activo else "gray"
            self.canvas.create_rectangle(c.x, c.y, c.x+40, c.y+20, fill=color)
            self.canvas.create_text(c.x+20, c.y-10, text=c.matricula)

        self.root.after(100, self.actualizar_canvas)


# Programa principal
if __name__ == "__main__":
    root = tk.Tk()
    app = InterfazCamiones(root)
    root.mainloop()
