import pandas as pd
import numpy as np

np.random.seed(42)

# Generate synthetic dataset
n_samples = 500
data = {
    "duration": np.random.randint(0, 1000, n_samples),
    "src_bytes": np.random.randint(0, 10000, n_samples),
    "dst_bytes": np.random.randint(0, 10000, n_samples),
    "wrong_fragment": np.random.randint(0, 3, n_samples),
    "urgent": np.random.randint(0, 2, n_samples),
    "hot": np.random.randint(0, 10, n_samples),
    "num_failed_logins": np.random.randint(0, 5, n_samples),
    "logged_in": np.random.randint(0, 2, n_samples),
    "num_compromised": np.random.randint(0, 10, n_samples),
    "su_attempted": np.random.randint(0, 2, n_samples),
    "num_root": np.random.randint(0, 10, n_samples),
    "label": np.random.choice(["Normal", "DoS", "Probe", "R2L", "U2R"], n_samples)
}

df = pd.DataFrame(data)
df.to_csv("cyber_data.csv", index=False)

print("✅ Synthetic cyber_data.csv generated with shape:", df.shape)
