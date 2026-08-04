"""
Configuration Manager

Purpose
-------
Load project configuration from YAML files.

Responsibilities
----------------
- Read settings.yaml
- Validate configuration
- Return configuration dictionary

This module should never
- download data
- train models
- perform calculations
"""
from pathlib import Path
import yaml

BASE_DIR = Path(__file__).resolve().parents[2]
CONFIG_DIR = BASE_DIR / "config"
DEFAULT_CONFIG = CONFIG_DIR / "settings.yaml"

def load_config(config_path: Path = DEFAULT_CONFIG) -> dict:
    """
    Load a YAML configuration file.
Parameters-config_path : Path-->Path to the YAML configuration file.
Returns : dict-->Parsed configuration.
    """
    #PSEUDOCODE - 
    #Step 1 : Check whether the configuration file exists
    #2 : Open the config file
    #3 : Parse yaml
    #4 : Ensure the config is not empty
    #5 : Return the config dictionary

    if not config_path.exists():
        raise FileNotFoundError(
            f"Configuration File not found : {config_path}"
        )
    
    with open(config_path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    return config