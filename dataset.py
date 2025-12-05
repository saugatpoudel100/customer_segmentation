"""
dataset.py
This file generates a synthetic customer dataset for segmentation.
Each customer has:
- CustomerID
- Age
- Annual Income (k$)
- Spending Score (1-100)
"""

import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Number of customers
num_customers = 200

# Generate data
data = {
    'CustomerID': range(1, num_customers + 1),
    'Age': np.random.randint(18, 70, size=num_customers),
    'Annual Income (k$)': np.random.randint(15, 150, size=num_customers),
    'Spending Score (1-100)': np.random.randint(1, 100, size=num_customers)
}

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('customers.csv', index=False)
print("Dataset 'customers.csv' created successfully!")
