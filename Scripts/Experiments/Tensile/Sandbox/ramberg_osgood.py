import numpy as np
import matplotlib.pyplot as plt

def ramberg_osgood_stress(train, E, sy, n):
    """
    Calculates stress using Ramberg-Osgood model.
    
    Args:
    - train: strain
    - E: Young's modulus
    - sy: yield stress
    - n: strain-hardening exponent
    
    Returns:
    - stress
    """
    stress = sy + E * train + (sy / n) * (train ** n)
    return stress

def plot_stress_strain_curve(E, sy, n, temperature):
    """
    Plots stress-strain curve using Ramberg-Osgood model.
    
    Args:
    - E: Young's modulus
    - sy: yield stress
    - n: strain-hardening exponent
    - temperature: temperature in degrees Celsius
    """
    # Convert temperature to Kelvin
    temperature_kelvin = temperature + 273.15
    
    # Strain values from 0 to 1
    strain = np.linspace(0, 1, 100)
    
    # Calculate stress using Ramberg-Osgood model
    stress = ramberg_osgood_stress(strain, E, sy, n)
    
    # Plot stress-strain curve
    plt.figure(figsize=(8, 6))
    plt.plot(strain, stress, label='Ramberg-Osgood')
    plt.title('Stress-Strain Curve for Tungsten at {}°C'.format(temperature))
    plt.xlabel('Strain')
    plt.ylabel('Stress (MPa)')
    plt.legend()
    plt.grid(True)
    plt.savefig(f'/home/alex/VirtualLab/Scripts/Experiments/Tensile/Sandbox/Ramberg{E}_{sy}_{n},.png')

# Material constants for tungsten at 400°C
E_tungsten = 400e3  # Young's modulus in MPa
sy_tungsten = 360e6  # Yield stress in MPa
n_tungsten = 0.13  # Strain-hardening exponent
temp = 600

# Plot stress-strain curve
plot_stress_strain_curve(E_tungsten, sy_tungsten, n_tungsten, temp)
