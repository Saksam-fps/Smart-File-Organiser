# Smart File Organizer
A command-line utility that groups files into folders based on file extension.

## Requirements
- Python 3.9 or newer
- No third-party packages

## Usage
Preview the planned changes first:

```bash
python organizer.py "/path/to/folder"
```

Actually move the files:

```bash
python organizer.py "/path/to/folder" --apply
```

## Features
- Groups common images, documents, spreadsheets, presentations, audio, video, archives and code files
- Unknown extensions go into `Other`
- Preview-first workflow; no changes without `--apply`
- Avoids overwriting duplicate filenames by adding a numeric suffix

## Safety
Test on a copy of sample files before using it on important folders. The script only examines files directly inside the selected folder, not nested folders.
