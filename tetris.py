
import tkinter as tk
from tkinter import messagebox
import random
import os

# Definición de piezas de Tetris (4x4 para todas las rotaciones)
PIEZAS = {
    'I': [
        [[0, 0, 0, 0], [1, 1, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0]],  # Horizontal
        [[0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0]],  # Vertical
        [[0, 0, 0, 0], [1, 1, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0]],
        [[0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0]]
    ],
    'O': [
        [[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]],
        [[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]],
        [[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]],
        [[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]
    ],
    'T': [
        [[0, 1, 0, 0], [1, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
        [[0, 1, 0, 0], [0, 1, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]],
        [[0, 0, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]],
        [[0, 1, 0, 0], [1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0]]
    ],
    'L': [
        [[1, 0, 0, 0], [1, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
        [[0, 1, 1, 0], [0, 1, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0]],
        [[0, 0, 0, 0], [1, 1, 1, 0], [0, 0, 1, 0], [0, 0, 0, 0]],
        [[0, 1, 0, 0], [0, 1, 0, 0], [1, 1, 0, 0], [0, 0, 0, 0]]
    ],
    'J': [
        [[0, 0, 1, 0], [1, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
        [[0, 1, 0, 0], [0, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]],
        [[0, 0, 0, 0], [1, 1, 1, 0], [1, 0, 0, 0], [0, 0, 0, 0]],
        [[1, 1, 0, 0], [0, 1, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0]]
    ],
    'S': [
        [[0, 1, 1, 0], [1, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
        [[0, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 0], [0, 0, 0, 0]],
        [[0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
        [[1, 0, 0, 0], [1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0]]
    ],
    'Z': [
        [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
        [[0, 0, 1, 0], [0, 1, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]],
        [[0, 0, 0, 0], [1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]],
        [[0, 1, 0, 0], [1, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]]
    ]
}

COLORES = {
    'I': 'cyan',
    'O': 'yellow',
    'T': 'purple',
    'L': 'orange',
    'J': 'blue',
    'S': 'green',
    'Z': 'red'
}

TETROMINOS = list(PIEZAS.keys())

class Tetris:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tetris Simple")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        self.tablero = [[None] * 10 for _ in range(20)]
        self.puntuacion = {'puntos': 0}
        self.juego_activo = False
        self.pausa = False
        self.tetromino_actual = None
        self.rotacion_actual = 0
        self.pieza_x = 0
        self.pieza_y = 0
        self.velocidad = 500
        self.canvas = None
        self.menu_frame = None
        
        self.mostrar_menu()

    def inicializar_tablero(self):
        self.tablero = [[None] * 10 for _ in range(20)]
        self.puntuacion['puntos'] = 0
        self.nueva_pieza()

    def nueva_pieza(self):
        self.tetromino_actual = random.choice(TETROMINOS)
        self.rotacion_actual = 0
        self.pieza_x = 3
        self.pieza_y = 0
        if self.colision():
            self.juego_activo = False
            messagebox.showinfo("Game Over", f"¡Juego terminado! Puntuación: {self.puntuacion['puntos']}")
            self.guardar_estadisticas()
            self.preguntar_reiniciar()

    def get_pieza_actual(self):
        return PIEZAS[self.tetromino_actual][self.rotacion_actual]

    def colision(self, dx=0, dy=0, rotacion=None):
        rot = rotacion if rotacion is not None else self.rotacion_actual
        pieza = PIEZAS[self.tetromino_actual][rot]
        for i, row in enumerate(pieza):
            for j, cell in enumerate(row):
                if cell:
                    x = self.pieza_x + j + dx
                    y = self.pieza_y + i + dy
                    if x < 0 or x >= 10 or y >= 20:
                        return True
                    if y >= 0 and self.tablero[y][x] is not None:
                        return True
        return False

    def fijar_pieza(self):
        pieza = self.get_pieza_actual()
        for i, row in enumerate(pieza):
            for j, cell in enumerate(row):
                if cell:
                    y = self.pieza_y + i
                    if y >= 0:
                        self.tablero[y][self.pieza_x + j] = self.tetromino_actual
        self.eliminar_lineas()
        self.nueva_pieza()

    def eliminar_lineas(self):
        lineas = 0
        i = 19
        while i >= 0:
            if all(self.tablero[i]):
                del self.tablero[i]
                self.tablero.insert(0, [None] * 10)
                lineas += 1
            else:
                i -= 1
        self.puntuacion['puntos'] += lineas * 100
        self.actualizar_puntuacion()

    def mover(self, dx, dy):
        if self.pausa or not self.juego_activo:
            return
        if not self.colision(dx, dy):
            self.pieza_x += dx
            self.pieza_y += dy
        elif dy > 0:
            self.fijar_pieza()
        self.dibujar()

    def rotar(self):
        if self.pausa or not self.juego_activo:
            return
        nueva_rot = (self.rotacion_actual + 1) % 4
        if not self.colision(rotacion=nueva_rot):
            self.rotacion_actual = nueva_rot
        self.dibujar()

    def dibujar(self):
        self.canvas.delete("all")
        for y in range(20):
            for x in range(10):
                color = COLORES.get(self.tablero[y][x], "black")
                self.canvas.create_rectangle(x*30, y*30, (x+1)*30, (y+1)*30, fill=color, outline="gray")
        
        pieza = self.get_pieza_actual()
        color = COLORES[self.tetromino_actual]
        for i, row in enumerate(pieza):
            for j, cell in enumerate(row):
                if cell:
                    x = self.pieza_x + j
                    y = self.pieza_y + i
                    if 0 <= y < 20:
                        self.canvas.create_rectangle(x*30, y*30, (x+1)*30, (y+1)*30, fill=color, outline="white")
        
        self.actualizar_puntuacion()

    def actualizar_puntuacion(self):
        self.canvas.create_text(300, 20, text=f"Puntos: {self.puntuacion['puntos']}", fill="white", font=("Arial", 12))

    def caer(self):
        if self.juego_activo and not self.pausa:
            self.mover(0, 1)
        self.root.after(self.velocidad, self.caer)

    def toggle_pausa(self):
        if self.juego_activo:
            self.pausa = not self.pausa
            self.menu_frame.children['!button'].config(text="Reanudar" if self.pausa else "Pausa")
            if not self.pausa:
                self.caer()

    def iniciar_partida(self):
        self.limpiar_ventana()
        self.juego_activo = True
        self.pausa = False
        self.inicializar_tablero()
        
        self.canvas = tk.Canvas(self.root, width=300, height=600, bg="black")
        self.canvas.pack(anchor="center", pady=10)
        
        # Menú en esquina superior izquierda
        self.menu_frame = tk.Frame(self.root, bg="black")
        self.menu_frame.place(x=10, y=10)
        tk.Button(self.menu_frame, text="Pausa", command=self.toggle_pausa, width=10).pack(pady=2)
        tk.Button(self.menu_frame, text="Reiniciar", command=self.iniciar_partida, width=10).pack(pady=2)
        tk.Button(self.menu_frame, text="Menú Principal", command=self.mostrar_menu, width=10).pack(pady=2)
        
        self.root.bind("<Left>", lambda e: self.mover(-1, 0))
        self.root.bind("<Right>", lambda e: self.mover(1, 0))
        self.root.bind("<Down>", lambda e: self.mover(0, 1))
        self.root.bind("<Up>", lambda e: self.rotar())
        
        self.dibujar()
        self.caer()

    def mostrar_menu(self):
        self.limpiar_ventana()
        self.juego_activo = False
        tk.Label(self.root, text="Tetris", font=("Arial", 20)).pack(pady=20)
        tk.Button(self.root, text="Iniciar partida", command=self.iniciar_partida, width=20).pack(pady=10)
        tk.Button(self.root, text="Mostrar reglas", command=self.mostrar_reglas, width=20).pack(pady=10)
        tk.Button(self.root, text="Mostrar puntuación", command=self.mostrar_puntuacion, width=20).pack(pady=10)
        tk.Button(self.root, text="Salir", command=self.salir, width=20).pack(pady=10)

    def limpiar_ventana(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.root.unbind("<Left>")
        self.root.unbind("<Right>")
        self.root.unbind("<Down>")
        self.root.unbind("<Up>")

    def mostrar_reglas(self):
        self.limpiar_ventana()
        tk.Label(self.root, text="Reglas de Tetris:", font=("Arial", 14)).pack(pady=10)
        reglas = [
            "1. Usa las flechas para mover la pieza.",
            "2. Flecha izquierda/derecha: Mover a los lados.",
            "3. Flecha abajo: Acelerar caída.",
            "4. Flecha arriba: Rotar pieza.",
            "5. Completa líneas para ganar puntos (100 por línea).",
            "6. Usa el menú en la esquina para pausar, reiniciar o volver.",
            "7. El juego termina si las piezas llegan arriba."
        ]
        for regla in reglas:
            tk.Label(self.root, text=regla, justify="left").pack(anchor="w")
        tk.Button(self.root, text="Volver al menú", command=self.mostrar_menu, width=20).pack(pady=20)

    def mostrar_puntuacion(self):
        self.limpiar_ventana()
        tk.Label(self.root, text="Puntuación:", font=("Arial", 14)).pack(pady=10)
        tk.Label(self.root, text=f"Puntos: {self.puntuacion['puntos']}").pack()
        tk.Button(self.root, text="Volver al menú", command=self.mostrar_menu, width=20).pack(pady=20)

    def guardar_estadisticas(self):
        with open("estadisticas.txt", "w") as file:
            file.write(f"Puntuación: {self.puntuacion['puntos']}\n")

    def preguntar_reiniciar(self):
        if messagebox.askyesno("Jugar de nuevo", "¿Quieres jugar otra partida?"):
            self.iniciar_partida()
        else:
            self.mostrar_menu()

    def salir(self):
        self.guardar_estadisticas()
        self.root.quit()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    Tetris().run()
