import numpy as np
import pandas as pd

# Number of samples
n_samples = 6000

# Generate random parameters
L = np.random.uniform(0.5, 5, n_samples)
P = np.random.uniform(100, 5000, n_samples)
E = np.random.uniform(1e10, 2e11, n_samples)
I = np.random.uniform(1e-8, 1e-5, n_samples)

# Deflection formula
deflection = (P * L**3) / (3 * E * I)

# Save dataset
df = pd.DataFrame({
    "Length": L,
    "Load": P,
    "Young_Modulus": E,
    "Moment_of_Inertia": I,
    "Deflection": deflection
})

df.to_csv("data/cantilever_dataset.csv", index=False)

print("Dataset generated successfully!")