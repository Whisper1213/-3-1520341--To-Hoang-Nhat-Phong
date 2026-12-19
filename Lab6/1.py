import numpy as np
import pandas as pd
np.random.seed(1)
n = 1000
df = pd.DataFrame({
    'date': np.random.choice(pd.date_range(start='2023-01-01', end='2024-12-31', freq='D'), size=n, replace=True),
    'revenue': np.round(np.random.uniform(500, 15000, size=n), 2),
    'users': np.random.randint(50, 1000, size=n),
    'conversion': np.round(np.random.uniform(0.01, 0.15, size=n), 4),
    'channel': np.random.choice(['organic', 'ads', 'email', 'social'], size=n),
    'region': np.random.choice(['North', 'South', 'East', 'West'], size=n),
})
