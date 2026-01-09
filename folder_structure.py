import os 
from pathlib import Path


def get_current_folder_structure(startpath):
    root_path = Path(startpath)
    ignored = {'.git', '.idea', '__pycache__', '.ipynb_checkpoints', '.vscode'}
    for root, dirs, files in os.walk(startpath):
        dirs[:] = [d for d in dirs if d not in ignored]
        level = root.replace(startpath, '').count(os.sep)
        indent = ' ' * 4 * (level)

        if level == 0:
            print(f"{os.path.basename(root)}/")
        else:
            print(f"{indent} {os.path.basename(root)}/")

        subindent = ' ' * 4 * (level + 1)
        for f in files:
            fp = os.path.join(root, f)
            size_mb = os.path.getsize(fp) / (1024 * 1024)
            if f.endswith('.mp4') or f.endswith('.csv'):
                print(f"{subindent} {f}  ({size_mb:.2f} MB) ")
            else:
                print(f"{subindent} {f}")
    print("=" * 60)

if __name__ == "__main__":
    get_current_folder_structure(".")
