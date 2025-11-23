import json
import os
from typing import Dict, Any
from agents import function_tool

USER_PROFILE_PATH = "user_profile.json"

def _read_user_profile() -> Dict[str, Any]:
    """Internal function to read user profile."""
    if not os.path.exists(USER_PROFILE_PATH):
        return {}
    
    try:
        with open(USER_PROFILE_PATH, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def _update_user_profile(key: str, value: str) -> str:
    """Internal function to update user profile."""
    profile = _read_user_profile()
    profile[key] = value
    
    with open(USER_PROFILE_PATH, "w") as f:
        json.dump(profile, f, indent=2)
        
    return f"Updated profile: Set '{key}' to '{value}'."

@function_tool
def read_user_profile() -> Dict[str, Any]:
    """
    Reads the user's profile from the local JSON file.
    Returns an empty dictionary if the file does not exist.
    """
    return _read_user_profile()

@function_tool
def update_user_profile(key: str, value: str) -> str:
    """
    Updates a specific key in the user's profile JSON file.
    Saves the updated profile to disk.
    
    Args:
        key: The key to update (e.g., "name", "preference").
        value: The value to set for the key.
        
    Returns:
        A confirmation message.
    """
    return _update_user_profile(key, value)
