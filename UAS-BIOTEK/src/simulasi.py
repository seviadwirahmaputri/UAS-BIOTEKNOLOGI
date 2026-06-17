import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

# -----------------------------
# Parameter sistem
# -----------------------------
Vmax = 5.0
Km = 2.0
Ki = 3.0

k2 = 1.0
k3 = 0.8
k4 = 0.3

X = 10  # substrat eksternal (diasumsikan konstan)

# -----------------------------
# Model dinamika metabolik
# -----------------------------
def model(y, t):
    A, B, P = y

    # laju reaksi enzimatik dengan feedback inhibition
    v1 = (Vmax * X) / ((Km + X) * (1 + P / Ki))

    # reaksi turunan
    v2 = k2 * A
    v3 = k3 * B
    v4 = k4 * A

    # sistem ODE
    dA_dt = v1 - v2 - v4
    dB_dt = v2 - v3
    dP_dt = v3

    return [dA_dt, dB_dt, dP_dt]

# -----------------------------
# Kondisi awal sistem
# -----------------------------
initial_conditions = [0.0, 0.0, 0.0]

# waktu simulasi
t = np.linspace(0, 50, 300)

# -----------------------------
# Penyelesaian numerik
# -----------------------------
solution = odeint(model, initial_conditions, t)

A = solution[:, 0]
B = solution[:, 1]
P = solution[:, 2]

# -----------------------------
# Visualisasi hasil simulasi
# -----------------------------
plt.figure(figsize=(8, 5))
plt.plot(t, A, label="Metabolite A")
plt.plot(t, B, label="Metabolite B")
plt.plot(t, P, label="Product P")

plt.xlabel("Time")
plt.ylabel("Concentration")
plt.title("Metabolic Pathway Simulation with Feedback Regulation")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig("output/hasil.png", dpi=300)
plt.show()

