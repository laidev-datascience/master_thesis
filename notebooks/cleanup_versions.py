from pathlib import Path
import re

# Folder containing versioned files
folder = Path(
    r"C:\Users\U1053399\OneDrive - Sanofi\Documents\UOC\tfm\master_thesis\data\processed"
)

# Match filenames ending in _YYYYMMDD_HHMMSS
pattern = re.compile(r"^(.*)_\d{8}_\d{6}$")

# Group files by base name
groups = {}

for file in folder.glob("*.csv"):
    match = pattern.match(file.stem)
    if match:
        base_name = match.group(1)
        groups.setdefault(base_name, []).append(file)

# Keep only the 2 newest versions
for base_name, files in groups.items():
    files_sorted = sorted(files, key=lambda x: x.stat().st_mtime, reverse=True)

    for old_file in files_sorted[2:]:
        print(f"Deleting: {old_file.name}")
        old_file.unlink()

print("Cleanup complete.")