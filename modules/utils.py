import os
import sys
import textwrap

def write_file(path: str, content: str, mode: str = "w", encoding: str = "utf-8"):
    dirpath = os.path.dirname(path)
    if dirpath:
        os.makedirs(dirpath, exist_ok=True)
    with open(path, mode, encoding=encoding) as f:
        f.write(content)

def read_file(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def safe_print(msg: str):
    print(msg)

def replace_in_file(path: str, old: str, new: str):
    content = read_file(path)
    content = content.replace(old, new)
    write_file(path, content)
