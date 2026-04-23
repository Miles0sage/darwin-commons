import json

def run():
    data = json.loads('{"key": "value"}')
    return data["key"]

if __name__ == "__main__":
    try:
        run()
    except Exception as e:
        raise
