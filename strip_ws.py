import sys
import os
from pathlib import Path

excluded_dirs = set([
  ".git",
  "node_modules",
  ".terraform",
  ".terraform.lock.hcl",
  ".venv",
  "venv",
  "__pycache__"
])

excluded_files = set([
  "tfplan",
  ".env",
  "requirements.txt"
])

excluded_extensions = set([
  ".png",
  ".jpg",
  ".pdf",
  ".svg",
  ".tar",
  ".env",
  ".zip"
])

def strip_trailing_whitespace(file: Path) -> None:
  print(f"File exits, will now strip of whitespace from the right for this file: {file}")
  with open(file, 'r+') as f:
    content = f.readlines()
    stripped_list = [x.rstrip() for x in content]

    while stripped_list and stripped_list[-1] == '':
      stripped_list.pop()

    f.seek(0)
    f.write('\n'.join(stripped_list))
    f.truncate()
    f.write('\n')

  print(f"✅ Cleaned {file}")


def check_path(path: Path) -> None:
  file = Path(path)

  if file.is_file():
    print(f"Yes it is a file!: {file}")
    print(f"type is: {type(file)}")
    strip_trailing_whitespace(file)
  else:
    print(f"not a file: {file}")


def walk(path: str) -> None:
  path = Path(path)
  if Path(path).is_file() and os.path.splitext(path)[1] in excluded_extensions:
    print(f"Extension is not allowed: {os.path.splitext(path)[1]}")
    return
  else:
    check_path(path)
  for root, dirs, files in os.walk(path):
    dirs[:] = [d for d in dirs if d not in excluded_dirs]
    files[:] = [f for f in files if os.path.splitext(f)[1] not in excluded_extensions]
    files[:] = [f for f in files if f not in excluded_files]
    print("Directory path: %s"%root)
    print("Directory Names: %s"%dirs)
    print("Files Names: %s"%files)

    if len(files) > 0:
      for file in files:
        check_path(os.path.join(root, file))
    print("\n\n\n")


if __name__ == "__main__":
  print(f"Number of path{'s' if len(sys.argv) > 2 else ''} given: {len(sys.argv) - 1}")
  if len(sys.argv) != 2:
    print("use python strip_ws.py <file-or-directory>")
    sys.exit(1)
  else:
    walk(sys.argv[1])
