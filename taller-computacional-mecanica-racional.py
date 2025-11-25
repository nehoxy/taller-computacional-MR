import math
import matplotlib.pyplot as plt

# Defino constantes
beta = math.radians(30) # Paso los grados a radianes
sinb = math.sin(beta) # Defino sen(30°) ( ya en readianes)
omega = 4.0 * math.pi  # Velocidad angular 4pi

# Defino R(t) y sus derivadas como funciones
def R(t):
    return 0.4 + 0.1 * math.sin(4 * math.pi * t)

def Rp(t):
    return 0.4 * math.pi * math.cos(4 * math.pi * t)

def Rppunto(t):
    return -1.6 * (math.pi)**2 * math.sin(4.0 * math.pi * t)

# Funcion aceleracion generica 
def a(t):
    R_val = R(t)
    Rp_val = Rp(t)
    return sinb * omega * math.sqrt((R_val * omega)**2 + (2 * Rp_val)**2)

# La aceleracion cuando la velocidad es maxima se da en t=0
t_cero = 0.0

a_val = a(t_cero) # Evaluo a(0)

print(f"La aceleración es: {a_val:.2f} m/s^2")

# Muestro algunos valores de a(t)
print("\nAceleracion en el tiempo")
dt = 0.01  # Intervalo de tiempo

for i in range(20): # Bucle para mostrar 20 valores de a(t)
    t_i = i * dt
    print(f"t={t_i: .3f} s → a({t_i}) = {a(t_i):.4f} m/s^2")

# --- Gráfico de la aceleración ---
times = [i/1000 for i in range(1001)]
acc_values = [a(t) for t in times]

plt.figure()
plt.plot(times, acc_values)
plt.xlabel("t (s)")
plt.ylabel("a(t) (m/s^2)")
plt.title("Aceleración a(t)")
plt.grid(True)
plt.show()

# --- Gráfico de la velocidad ---
times = [i/1000 for i in range(1001)]
Rp_values = [Rp(t) for t in times]

plt.figure()
plt.plot(times, Rp_values,color='red')
plt.xlabel("t (s)")
plt.ylabel("R'(t) (m/s^2)")
plt.title("Velocidad R'(t)")
plt.grid(True)
plt.show()