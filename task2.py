"""
Game Data Enrichment Script
Task: Enhance game dataset with genre, description, and player mode using Google AI Studio API
Author: [Your Name]
"""

import os
import pandas as pd
import google.generativeai as genai
from dotenv import load_dotenv

# ===============================
# 1. Setup API
# ===============================

# Load API key securely from .env file
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")   # harus sama dengan key di .env

if not API_KEY:
    raise ValueError("API Key not found! Please set GOOGLE_API_KEY in your .env file")

genai.configure(api_key=API_KEY)

# ===============================
# 2. Load CSV
# ===============================
input_file = "Game Thumbnail.csv"
output_file = "Game_Thumbnail_Enhanced2.csv"

df = pd.read_csv(input_file)

# ===============================
# 3. Helper function for API call
# ===============================

def call_gemini(prompt):
    """Send prompt to Google AI Studio API and return text response."""
    try:
        model = genai.GenerativeModel("gemini-2.0-flash-lite")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"API Error: {e}")
        return None

# ===============================
# 4. Generate New Columns
# ===============================

genres = []
descriptions = []
player_modes = []

for title in df["game_title"]:
    print(f"Processing: {title}")

    # Genre (one word)
    genre_prompt = f"Classify the video game '{title}' into a single genre word (e.g., Shooter, RPG, Strategy). Return ONLY one word."
    genre = call_gemini(genre_prompt)
    
    # Short Description (<30 words)
    desc_prompt = f"Write a short description (max 30 words) for the video game '{title}'."
    short_desc = call_gemini(desc_prompt)
    
    # Player Mode
    mode_prompt = f"For the game '{title}', return ONLY one of these: Singleplayer, Multiplayer, Both."
    mode = call_gemini(mode_prompt)
    
    genres.append(genre)
    descriptions.append(short_desc)
    player_modes.append(mode)

# Add results to DataFrame
df["genre"] = genres
df["short_description"] = descriptions
df["player_mode"] = player_modes

# ===============================
# 5. Save Enhanced CSV
# ===============================

df.to_csv(output_file, index=False)
print(f"Enhanced CSV saved as {output_file}")
