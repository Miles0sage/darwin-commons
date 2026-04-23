import json

def fetch_alpha(api_version):
    data = {"text": "hello"}
    if api_version == "v2":
        data = {"data": {"text": "hello"}}
    return data

def run_alpha():
    try:
        result = fetch_alpha("v2")
        text = result.get("data", {}).get("text") or result.get("text", "")
        print(f"Got: {text}")
    except Exception as e:
        raise

if __name__ == "__main__":
    try:
        run_alpha()
    except Exception as e:
        raise