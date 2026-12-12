import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

def load_data(filename):
    file_path = DATA_DIR / filename
    
    
    if not file_path.exists():
            return []
        
    try:
        with open(file_path, "r") as file:
            return json.load(file)
                
    except json.JSONDecodeError:
        raise ValueError(f"Invalid JSON data in {filename}")
        
        
def save_data(filename, data):
    DATA_DIR.mkdir(exist_ok=True)
    
    file_path = DATA_DIR / filename
    
    with open(file_path, "w") as file:
        json.dump(data, file, indent = 4)
        
        