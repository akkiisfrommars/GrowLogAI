import json

def load_entries(filepath):
    """Loads diary entries from a JSON file."""
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return []
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from {filepath}")
        return []

def save_analysis(filepath, analysis_data):
    """Saves analysis results to a JSON file."""
    try:
        with open(filepath, 'w') as f:
            json.dump(analysis_data, f, indent=4)
    except IOError:
        print(f"Error: Could not write to file at {filepath}")
