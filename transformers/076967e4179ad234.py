try:
    raise ValueError("outer")
except ValueError:
    # Inside an exception handler, CPython 3.9-3.11 bug:
    # the TypeError normalizer fails so a raw KeyError surfaces
    dict({'id': 1}, **{'id': 2})
