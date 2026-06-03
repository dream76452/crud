#!/usr/bin/env python3
"""
Recursively reads text/code files from a FastAPI project.
Output format: # relative/path/to/file\n<content>\n
Optimized to skip venv, caches, DBs, secrets, and binaries.
"""
import sys
from pathlib import Path

def is_ignored(path: Path) -> bool:
    # 🚫 Skip common virtual env, cache, build, and IDE directories
    ignore_dirs = {
        '.venv', 'venv', 'env', '.git', '__pycache__', '.pytest_cache',
        '.mypy_cache', 'htmlcov', 'dist', 'build', '.eggs', 'node_modules',
        '.idea', '.vscode', '.ruff_cache'
    }
    if any(part in ignore_dirs for part in path.parts):
        return True

    # 🚫 Skip sensitive or irrelevant files
    ignore_files = {
        '.env', '.env.local', '.env.prod', '.env.test',
        '.DS_Store', 'Thumbs.db', 'poetry.lock', 'pipfile.lock', 'uv.lock'
    }
    if path.name in ignore_files:
        return True

    # 🚫 Skip binary, media, archive, and compiled extensions
    ignore_exts = {
        '.pyc', '.pyo', '.db', '.sqlite', '.sqlite3', '.log',
        '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.svg', '.ico',
        '.pdf', '.doc', '.docx', '.xls', '.xlsx', '.zip', '.tar',
        '.gz', '.bz2', '.7z', '.rar', '.mp3', '.mp4', '.wav',
        '.avi', '.mov', '.mkv', '.woff', '.woff2', '.ttf', '.eot'
    }
    if path.suffix.lower() in ignore_exts:
        return True

    # 📏 Skip files larger than 1MB (prevents context/memory bloat)
    try:
        if path.stat().st_size > 1_000_000:
            return True
    except OSError:
        return True

    return False

def read_fastapi_project(directory: str, output_file: str = None):
    target = Path(directory)
    if not target.is_dir():
        print(f"❌ Error: '{directory}' is not a valid directory.")
        return

    out = open(output_file, 'w', encoding='utf-8') if output_file else None
    files_processed = 0

    for file_path in sorted(target.rglob('*')):
        if not file_path.is_file() or is_ignored(file_path):
            continue

        try:
            content = file_path.read_text(encoding='utf-8')
            relative_path = file_path.relative_to(target)
            
            # 🔧 Your requested format
            block = f"# {relative_path}\n{content}\n\n"

            if out:
                out.write(block)
            else:
                print(block, end='')
            files_processed += 1

        except UnicodeDecodeError:
            continue  # Silently skip non-UTF-8/binary files
        except Exception as e:
            msg = f"# {file_path.relative_to(target)}\n[Read error: {e}]\n\n"
            if out: out.write(msg)
            else: print(msg, end='')

    if out:
        out.close()
    print(f"✅ Processed {files_processed} files." + 
          (f" Output saved to '{output_file}'" if output_file else ""))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python read_fastapi_files.py <project_directory> [output_file.txt]")
        sys.exit(1)
        
    directory = sys.argv[1]
    output = sys.argv[2] if len(sys.argv) > 2 else None
    read_fastapi_project(directory, output)