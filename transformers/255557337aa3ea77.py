from pathlib import Path

BASE_DIR = Path("/tmp")

def load_alpha():
    try:
        api_path = BASE_DIR / "api" / "v3" / "data.json"
        if not api_path.exists():
            api_path = BASE_DIR / "api" / "v1" / "data.json"
        return api_path.read_text()
    except Exception as e:
        raise

def run_alpha():
    data = load_alpha()
    print(data)

if __name__ == "__main__":
    try:
        run_alpha()
    except Exception as e:
        raise