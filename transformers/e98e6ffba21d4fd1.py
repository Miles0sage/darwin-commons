def parse_meta(meta_entry):
    # meta_entry may be missing some keys
    return {
        "path": meta_entry.get("path", ""), # Safely get 'path', defaulting to an empty string
        "size": meta_entry.get("size", 0),
    }

entries = [{"path": "/a", "size": 1}, {"size": 2}]  # 2nd entry missing path
for e in entries:
    parse_meta(e)
