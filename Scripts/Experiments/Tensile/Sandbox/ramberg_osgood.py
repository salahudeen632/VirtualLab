# %%
import numpy as np
import matplotlib.pyplot as plt
import csv
from itertools import zip_longest
from scipy.optimize import fsolve

# Material parameters for tungsten at 400°C
E = 390e9  # Young's modulus in Pascals (Pa)
sigma_0 = 550e6  # Reference stress in Pascals (Pa)
K = 0.002  # Material constant (dimensionless)
n = 5  # Hardening exponent (dimensionless)

def calculate_sigma(epsilon, E, sigma_0, K, n):
    """
    Calculate stress using the Ramberg-Osgood equation by solving the implicit equation.
    
    Parameters:
    epsilon (array): Strain values (dimensionless)
    E (float): Young's modulus in Pascals (Pa)
    sigma_0 (float): Reference stress in Pascals (Pa)
    K (float): Material constant (dimensionless)
    n (float): Hardening exponent (dimensionless)
    
    Returns:
    array: Stress values in Pascals (Pa)
    """
    def implicit_equation(sigma, epsilon, E, sigma_0, K, n):
        return (sigma / E) + K * (sigma / sigma_0)**n - epsilon
    
    sigma = np.zeros_like(epsilon)
    for i, eps in enumerate(epsilon):
        sigma[i] = fsolve(implicit_equation, eps * E, args=(eps, E, sigma_0, K, n))
    return sigma

# Define the strain range for the plot (from 0 to a maximum strain)
max_strain = 0.03
epsilon = np.linspace(0, max_strain, 200)

# Calculate the stress using the Ramberg-Osgood equation
sigma = calculate_sigma(epsilon, E, sigma_0, K, n)

# Define a threshold for the plastic strain component
epsilon_plastic_threshold = 1e-5  # Adjust this threshold as needed

# Calculate the plastic strain component
plastic_strain_component = K * (sigma / sigma_0)**n

# Identify the point where the material starts to yield significantly
yield_start_index = np.argmax(plastic_strain_component > epsilon_plastic_threshold)

# Trim the elastic portion
epsilon_trimmed = epsilon[yield_start_index:]
sigma_trimmed = sigma[yield_start_index:]

# Round values to four significant figures
epsilon_trimmed = np.round(epsilon_trimmed, 6)
sigma_trimmed = np.round(sigma_trimmed, 1)

# Plot the stress-strain curve
plt.figure(figsize=(10, 6))
plt.plot(epsilon, sigma / 1e6, label='Tungsten at 400°C (Full)')
plt.plot(epsilon_trimmed, sigma_trimmed / 1e6, label='Tungsten at 400°C (Plastic)', linestyle='--')
plt.xlabel('Strain (dimensionless)')
plt.ylabel('Stress (MPa)')
plt.title('Stress-Strain Curve for Tungsten at 400°C')
plt.legend()
plt.grid(True)
plt.show()

# Save data to a CSV file, omitting the elastic portion
outputfile = '/home/alex/VirtualLab/Materials/Tungsten_400/Elastic_Yield_Plastic.dat'
with open(outputfile, 'w') as f:
    writer = csv.writer(f, delimiter='\t')
    writer.writerows(zip_longest(epsilon_trimmed, sigma_trimmed))

# %%
