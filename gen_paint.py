import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

# Config
num_shades = 600  # Change to 500–1000 as needed
color_families = ["warm", "cool", "neutral", "bold"]
moods = ["calm", "vibrant", "natural", "luxury"]

# Base HEX palettes for each family
base_colors = {
    "warm": ["#F4EFE6", "#D6D2C4", "#7A8450", "#D99C6C", "#DDAD78", "#F1DBDC"],
    "cool": ["#1F2A44", "#2E2E2E", "#6F8292", "#70B2D9", "#6EC5C3", "#CFE8E9"],
    "neutral": ["#D6D2C4", "#E0D6C8", "#CFCFCF", "#BFBFBF", "#F5F5F5", "#EDEDED"],
    "bold": ["#800000", "#003366", "#660066", "#FFD700", "#FF4500", "#2F4F4F"]
}

# Helper function: slightly vary RGB
def vary_color(hex_code, variance=25):
    rgb = [int(hex_code[i:i+2],16) for i in (1,3,5)]
    rgb = [min(255, max(0, c + random.randint(-variance, variance))) for c in rgb]
    return "#{:02X}{:02X}{:02X}".format(*rgb)

# Generate shades
shades = []
shade_id = 1

for _ in range(num_shades):
    family = random.choice(color_families)
    mood = random.choice(moods)
    base_hex = random.choice(base_colors[family])
    hex_code = vary_color(base_hex)
    shade_name = f"{family.capitalize()} {mood.capitalize()} {shade_id}"
    trend_score = round(random.uniform(0.65, 0.95), 2)
    shades.append([shade_name, hex_code, family, mood, trend_score])
    shade_id += 1

# Create DataFrame
df = pd.DataFrame(shades, columns=["shade_name","hex","color_family","mood","trend_score"])

# Optional: Shuffle
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Save
df.to_csv("Task 3/paint_catalog.csv", index=False)

print(f"Generated {len(df)} shades")
print("Saved as 'Task 3/paint_catalog.csv'")

