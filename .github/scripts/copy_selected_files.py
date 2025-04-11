# .github/scripts/copy_selected_files.py
import sys
import shutil
from pathlib import Path

# Files/dirs to EXCLUDE from publishing
EXCLUDE_ITEMS = {'.git', '.github', '.obsidian', 'README.md', 'private_notes'}

# Optional: Files to INCLUDE even if in excluded directories
FORCE_INCLUDE = {'Dusk of the Final Day - Light Between Worlds.md'}

def copy_selected_files(source_dir, target_dir):
    source = Path(source_dir)
    target = Path(target_dir)
    
    for item in source.rglob('*'):
        # Skip excluded items
        if any(excluded in item.parts for excluded in EXCLUDE_ITEMS):
            # Unless explicitly included
            if item.name not in FORCE_INCLUDE:
                continue
        
        # Create relative path
        rel_path = item.relative_to(source)
        dest_path = target / rel_path
        
        # Copy file or create directory
        if item.is_file():
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, dest_path)
        elif item.is_dir() and not dest_path.exists():
            dest_path.mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python copy_selected_files.py <source_dir> <target_dir>")
        sys.exit(1)
        
    copy_selected_files(sys.argv[1], sys.argv[2])