import shutil
from pathlib import Path
from utils.context_managers import FileContextManager

def create_file(path: str):
    with FileContextManager(path, 'w') as file:
        pass

def read_file(path: str) -> str:
    with FileContextManager(path, 'r') as file:
        return file.read()

def write_file(path: str, data: str):
    with FileContextManager(path, 'w') as file:
        file.write(data)

def append_file(path: str, data: str):
    with FileContextManager(path, 'a') as file:
        file.write(data)

def copy_file(src: str, dst: str):
    shutil.copyfile(src, dst)

def move_file(src: str, dst: str):
    shutil.move(src, dst)

def delete_file(path: str):
    Path(path).unlink()