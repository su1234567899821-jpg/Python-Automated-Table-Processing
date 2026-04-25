import random
import pandas as pd
import numpy as np

# Set random seed for reproducibility
random.seed(42)

# Function to generate messy data

def generate_dirty_data(num_rows):
    data = []
    for _ in range(num_rows):
        name = random.choice(["John Doe", "Jane Smith", "Alice Johnson", "Bob Brown", None, "", "   "])
        age = random.choice([random.randint(18, 90), None])
        email = random.choice(["john@example.com", "jane@domain", "alice@domain.com", "bob@domain.com", None, "invalid-email", "", "   "])
        salary = random.choice([random.randint(30000, 120000), None, None])
        if random.random() < 0.1:
            salary = None  # Introduce missing values
        if random.random() < 0.05:
            name = name.strip() if name else name  # Formatting issue
        data.append([name, age, email, salary])
    
    return pd.DataFrame(data, columns=["Name", "Age", "Email", "Salary"]).sample(frac=1).reset_index(drop=True)  # Shuffle the dataframe

# Generate 1 million rows of dirty data
dirty_data = generate_dirty_data(1000000)

# Introduce duplicates
duplicates = dirty_data.sample(frac=0.01)
dirty_data = pd.concat([dirty_data, duplicates]).reset_index(drop=True)

# Save to CSV with encoding issues (e.g., mixed encodings)
dirty_data.to_csv('dirty_data.csv', index=False, encoding='utf-8')  
# Open the file in binary mode and mess up some characters
with open('dirty_data.csv', 'rb+') as f:
    content = f.read()
    f.seek(0)
    messed_up_content = content.replace(b'john', b'johhn')  # Introduce mixed encoding issues
    f.write(messed_up_content)

print('Generated dirty data with 1 million rows and various quality issues.')