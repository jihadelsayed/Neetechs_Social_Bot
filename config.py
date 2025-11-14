import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

DB_URL = os.getenv("DB_URL", "sqlite:///neetechs_social.db")

# Platforms toggles
ENABLE_INSTAGRAM = True
ENABLE_X = False
ENABLE_YOUTUBE = False
ENABLE_LINKEDIN = False
