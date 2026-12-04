from pathlib import Path

# Project Settings

SEASON = "2025-26"
SEASON_TYPE = "Regular Season"
MIN_MINUTES = 250

# Project Paths

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SEASON_FOLDER = SEASON.replace("-", "_")

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw" / SEASON_FOLDER
INTERIM_DATA_DIR = PROJECT_ROOT / "data" / "interim" / SEASON_FOLDER
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed" / SEASON_FOLDER
METADATA_DIR = PROJECT_ROOT / "data" / "metadata"

SQL_DIR = PROJECT_ROOT / "sql"

FIGURES_DIR = PROJECT_ROOT / "figures"

# Raw Datasets Required

REQUIRED_RAW_TABLES = [
    "base_stats",
    "advanced_stats",
    "scoring_stats",
    "passing_stats",
    "rebounding_stats",
    "possessions_stats",
    "drives_stats",
    "catchshoot_stats",
    "pullupshot_stats",
    "posttouch_stats",
    "painttouch_stats",
    "shot_locations",
    "hustle_stats",
]