# app/core/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "Gambling Slayer GESE")
    DEBUG: bool = os.getenv("DEBUG", "True") == "True"
    
    # Keywords
    SEARCH_KEYWORDS: list = os.getenv("SEARCH_KEYWORDS", "").split(",")
    CRITICAL_KEYWORDS: list = os.getenv("CRITICAL_KEYWORDS", "").split(",")
    PAYMENT_KEYWORDS: list = os.getenv("PAYMENT_KEYWORDS", "").split(",")
    GAMING_KEYWORDS: list = os.getenv("GAMING_KEYWORDS", "").split(",")
    DEFACE_KEYWORDS: list = os.getenv("DEFACE_KEYWORDS", "").split(",")
    
    # Scraping
    SCRAPE_INTERVAL_MINUTES: int = int(os.getenv("SCRAPE_INTERVAL_MINUTES", 30))
    MAX_RESULTS_PER_KEYWORD: int = int(os.getenv("MAX_RESULTS_PER_KEYWORD", 10))

settings = Settings()