#!/usr/bin/env python3
"""Copy all .ascl files from Ableton Live to asclpy/tunings directory."""

import shutil
from pathlib import Path

# Source and destination directories
SOURCE_DIR = Path("/Applications/Ableton Live 12 Beta.app/Contents/App-Resources/Core Library/Tunings")
DEST_DIR = Path("./tunings")

def copy_ascl_files():
    """Copy all .ascl files maintaining subdirectory structure."""
    
    # Find all .ascl files in source directory
    ascl_files = list(SOURCE_DIR.rglob("*.ascl"))
    
    print(f"Found {len(ascl_files)} .ascl files")
    
    for source_file in ascl_files:
        # Calculate relative path from source directory
        relative_path = source_file.relative_to(SOURCE_DIR)
        
        # Create destination path
        dest_file = DEST_DIR / relative_path
        
        # Create destination directory if it doesn't exist
        dest_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Copy file
        shutil.copy2(source_file, dest_file)
        print(f"Copied: {relative_path}")
    
    print(f"\nCompleted! Copied {len(ascl_files)} files to {DEST_DIR}")

if __name__ == "__main__":
    copy_ascl_files()
