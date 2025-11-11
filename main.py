import numpy as np
import matplotlib.pyplot as plt

def generate_synthetic_spectrum(star_type, wavelength_range=(3000, 7000), resolution=1):
    """
    Generates a synthetic stellar spectrum based on star type.
    Simplified model for demonstration purposes.
    """
    wavelengths = np.arange(wavelength_range[0], wavelength_range[1], resolution)
    flux = np.zeros_like(wavelengths, dtype=float)

    # Base continuum (blackbody-like)
    temperature = 0
    if star_type == "O":
        temperature = 40000
    elif star_type == "B":
        temperature = 20000
    elif star_type == "A":
        temperature = 9000
    elif star_type == "F":
        temperature = 7000
    elif star_type == "G":
        temperature = 6000
    elif star_type == "K":
        temperature = 4500
    elif star_type == "M":
        temperature = 3500
    else:
        raise ValueError("Invalid star type.")

    flux = (wavelengths / 5000)**-2 * np.exp(-wavelengths / (temperature * 10)) # Simplified blackbody approximation

    # Add absorption lines (simplified)
    if star_type in ["A", "F", "G", "K", "M"]:
        # Hydrogen alpha
        center = 6563
        width = 10
        depth = 0.5
        gaussian = depth * np.exp(-((wavelengths - center) ** 2) / (2 * width ** 2))
        flux -= gaussian * flux.max()

    if star_type in ["G", "K", "M"]:
        # Calcium II K line
        center = 3933
        width = 8
        depth = 0.4
        gaussian = depth * np.exp(-((wavelengths - center) ** 2) / (2 * width ** 2))
        flux -= gaussian * flux.max()

        # Magnesium b lines
        center = 5175
        width = 7
        depth = 0.3
        gaussian = depth * np.exp(-((wavelengths - center) ** 2) / (2 * width ** 2))
        flux -= gaussian * flux.max()

    # Add noise
    noise_level = 0.05 * flux.max()
    noise = np.random.normal(0, noise_level, len(wavelengths))
    flux += noise

    return wavelengths, flux

def classify_star(spectrum):
    """
    Classifies a star based on its spectrum.
    Simplified classification based on line ratios.
    """
    wavelengths, flux = spectrum

    # Find indices near key spectral lines
    h_alpha_index = np.argmin(np.abs(wavelengths - 6563))
    ca_k_index = np.argmin(np.abs(wavelengths - 3933))

    # Estimate line strengths (simplified - just flux at line center)
    h_alpha_strength = flux[h_alpha_index]
    ca_k_strength = flux[ca_k_index]

    # Classify based on line ratio (very simplified)
    if h_alpha_strength < 0.7 * np.max(flux) and ca_k_strength < 0.7 * np.max(flux):
        return "G/K/M"
    elif h_alpha_strength < 0.85 * np.max(flux):
        return "A/F"
    else:
        return "O/B"

# Generate synthetic spectra for different star types
star_types = ["O", "A", "G", "M"]
spectra = {star_type: generate_synthetic_spectrum(star_type) for star_type in star_types}

# Classify the generated spectra
classifications = {star_type: classify_star(spectra[star_type]) for star_type in star_types}

# Plot the spectra and classifications
plt.figure(figsize=(12, 8))
for i, star_type in enumerate(star_types):
    wavelengths, flux = spectra[star_type]
    plt.subplot(2, 2, i + 1)
    plt.plot(wavelengths, flux)
    plt.xlabel("Wavelength (Angstroms)")
    plt.ylabel("Flux")
    plt.title(f"Star Type: {star_type}, Classified as: {classifications[star_type]}")
    plt.grid(True)

plt.tight_layout()
plt.show()