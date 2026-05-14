from pathlib import Path

def createDir(name):
    Path(f"{name}s").mkdir(exist_ok=True)
    Path(f"{name}s/{name}.py").touch()
    Path(f"{name}s/test_{name}.py").touch()

def main():
    name = input("Package name: ")
    createDir(name)
    
if __name__ == "__main__":
    main()