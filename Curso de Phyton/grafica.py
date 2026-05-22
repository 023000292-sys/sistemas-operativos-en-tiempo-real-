import numpy as np
import matplotlib.pyplot as plt

# Definir la función f(x) = 1/x^2
def f(x):
    return 1 / x**2

# Definir el intervalo y el número de rectángulos
a, b = 0.01, 1  # comenzamos en 0.01 para evitar el infinito
n = 10
delta_x = (b - a) / n

# Puntos de la izquierda y derecha
x_left = np.linspace(a, b - delta_x, n)
x_right = np.linspace(a + delta_x, b, n)

# Crear la gráfica
x = np.linspace(a, b, 400)
y = f(x)

plt.plot(x, y, label=r'$y = \frac{1}{x^2}$', color='blue')

# Rectángulos de la Suma de Riemann por la izquierda
plt.bar(x_left, f(x_left), width=delta_x, align='edge', color='red', alpha=0.3, label='Suma Izquierda', edgecolor='black')

# Rectángulos de la Suma de Riemann por la derecha
plt.bar(x_right, f(x_right), width=delta_x, align='edge', color='green', alpha=0.3, label='Suma Derecha', edgecolor='black')

# Configuración de la gráfica
plt.xlim([a, b])
plt.ylim([0, 11000])
plt.title('Estimación del área bajo la curva $y = \\frac{1}{x^2}$')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()

# Mostrar la gráfica
plt.show()
