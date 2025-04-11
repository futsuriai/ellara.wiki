import sys
import shutil
from pathlib import Path

# Files/dirs to EXCLUDE from publishing
EXCLUDE_ITEMS = {'.git', '.github', '.obsidian', 'README.md', 'private_notes'}

# Optional: Files to INCLUDE even if in excluded directories
FORCE_INCLUDE = {'Dusk of the Final Day - Light Between Worlds.md'}

def copy_selected_files(source_dir, target_dir):
    source = Path(source_dir).resolve()
    target = Path(target_dir).resolve()
    
    # Prevent recursion - skip the target directory if it's inside the source
    if target.is_relative_to(source):
        target_rel = target.relative_to(source)
        EXCLUDE_ITEMS.add(target_rel.parts[0])  # Add the target directory name to exclusions
    
    # Create index file
    target.mkdir(parents=True, exist_ok=True)
    with open(target / "index.md", "w") as f:
        f.write("# Project Documentation\n\n")
        f.write("Welcome to the published documentation.\n\n")
    
    # Create .nojekyll file (optional - uncomment if you want to bypass Jekyll processing)
    # with open(target / ".nojekyll", "w") as f:
    #     pass
    
    for item in source.rglob('*'):
        # Skip excluded items
        if any(excluded in item.parts for excluded in EXCLUDE_ITEMS):
            # Unless explicitly included
            if item.name not in FORCE_INCLUDE:
                continue
                
        # Skip the target directory itself to prevent recursion
        if item.is_relative_to(target):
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
    print(f"Files successfully copied to {sys.argv[2]}")