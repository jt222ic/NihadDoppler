import matplotlib.pyplot as plt
import numpy as np

# Setup
frequencies = [24e9, 3e9, 10e9]
delta_f = [1600, 2000, 80000]  # Frequency shifts in Hz
labels = ['Polisradar (Bil)', 'Väderradar (Regn)', 'Militärradar (Missil)']
colors = ['blue', 'green', 'red']

# Doppler-formel: v = Δf * c / (2 * f0)
c = 3e8  # Ljusets hastighet i m/s
velocities = [(df * c) / (2 * f0) for df, f0 in zip(delta_f, frequencies)]  # i m/s

# Omvandla till km/h
velocities_kmh = [v * 3.6 for v in velocities]

# Rita grafen
plt.figure(figsize=(10, 6))
bars = plt.bar(labels, velocities_kmh, color=colors)
plt.title("Dopplereffekt i olika radarsystem", fontsize=16)
plt.ylabel("Uppmätt hastighet (km/h)", fontsize=12)
plt.ylim(0, max(velocities_kmh) * 1.2)

# Lägg till värden ovanför staplarna
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, yval + 30, f"{int(yval)} km/h", ha='center', va='bottom', fontsize=10)

plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()