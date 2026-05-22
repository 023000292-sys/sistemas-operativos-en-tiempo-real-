import tkinter as tk
from tkinter import messagebox
import random

class JuegoMatematicas:
    def __init__(self, root):
        self.root = root
        self.root.title("Juego de Matemáticas")
        
        self.puntuacion = 0
        self.num_preguntas = 5
        self.pregunta_actual = 0
        
        self.crear_widgets()
        self.generar_pregunta()

    def crear_widgets(self):
        self.label_pregunta = tk.Label(self.root, text="", font=("Arial", 16))
        self.label_pregunta.pack(pady=20)

        self.entrada_respuesta = tk.Entry(self.root, font=("Arial", 16))
        self.entrada_respuesta.pack(pady=10)

        self.boton_enviar = tk.Button(self.root, text="Enviar", command=self.verificar_respuesta, font=("Arial", 16))
        self.boton_enviar.pack(pady=10)

    def generar_pregunta(self):
        operadores = ['+', '-', '*']
        self.operador = random.choice(operadores)
        
        self.num1 = random.randint(1, 10)
        self.num2 = random.randint(1, 10)
        
        if self.operador == '+':
            self.respuesta_correcta = self.num1 + self.num2
        elif self.operador == '-':
            self.respuesta_correcta = self.num1 - self.num2
        elif self.operador == '*':
            self.respuesta_correcta = self.num1 * self.num2

        pregunta = f"{self.num1} {self.operador} {self.num2} = ?"
        self.label_pregunta.config(text=pregunta)

    def verificar_respuesta(self):
        try:
            respuesta_usuario = int(self.entrada_respuesta.get())
            if respuesta_usuario == self.respuesta_correcta:
                self.puntuacion += 1
                messagebox.showinfo("Correcto", "¡Respuesta correcta!")
            else:
                messagebox.showerror("Incorrecto", f"La respuesta correcta era {self.respuesta_correcta}.")
        except ValueError:
            messagebox.showerror("Error", "Por favor, ingresa un número entero.")

        self.pregunta_actual += 1
        if self.pregunta_actual >= self.num_preguntas:
            self.mostrar_puntuacion()
        else:
            self.generar_pregunta()

    def mostrar_puntuacion(self):
        messagebox.showinfo("Fin del Juego", f"Tu puntuación final es {self.puntuacion} de {self.num_preguntas}.")
        self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = JuegoMatematicas(root)
    root.mainloop()

