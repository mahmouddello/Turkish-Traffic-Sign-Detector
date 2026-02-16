def read_names_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return [l.strip() for l in f.readlines()]