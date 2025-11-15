import numpy as np

# Paramètre variationnel (à optimiser)
alpha = 0.8

# Nombre d'échantillons Monte Carlo
N = 100_000

# Échantillonnage : densité radiale pour |Ψ|^2 ~ e^{-2αr}
# Distribution analytique : p(r) = 4π r^2 e^{-2αr}
r = np.random.exponential(scale=1/(2*alpha), size=N)

# Calcul de l'énergie locale
E_L = -0.5 * alpha**2 + (alpha - 1) / r

# Moyenne Monte Carlo
E_mean = np.mean(E_L)
E_std = np.std(E_L) / np.sqrt(N)

print(f"E(alpha={alpha:.2f}) = {E_mean:.5f} ± {E_std:.5f} Hartree")

alphas = np.linspace(0.5, 1.5, 30)
energies = []

for a in alphas:
    r = np.random.exponential(scale=1/(2*a), size=N)
    E_L = -0.5 * a**2 + (a - 1) / r
    energies.append(np.mean(E_L))

import matplotlib.pyplot as plt
plt.plot(alphas, energies, 'o-')
plt.xlabel("alpha")
plt.ylabel("E(alpha) [Hartree]")
plt.axhline(-0.5, color='r', linestyle='--', label="Exact E0 = -0.5")
plt.legend()
plt.show()
