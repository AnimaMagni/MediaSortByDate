# Media Sorter by Date (Jalali & Gregorian)

A simple Python project that automatically organizes photos and videos into
folders based on the date they were taken (or last modified). Two versions
are included, depending on which calendar system you prefer:

| Script | Calendar Used | Folder Example |
|---|---|---|
| `ppl_jalali` | Jalali (Persian/Shamsi) | `1403-05` |
| `ppl_gregorian.py` | Gregorian (standard) | `2024-08` |

Both scripts share the exact same logic — they only differ in how the
date is converted for folder naming. The script reads EXIF metadata from
images whenever available, and falls back to the file's last modified
date for videos or files without EXIF data.

---

## ✨ Features

- Automatically scans a source folder for media files
- Reads the original capture date from image EXIF data (when available)
- Falls back to file modification date for videos and non-EXIF files
- Creates folders in `YYYY-MM` format (Jalali or Gregorian, depending on script)
- Moves files with no detectable date into an `UnknownDate` folder
- Supports images, videos, and audio files

---

## 📦 Requirements

- Python 3.8 or higher
- The packages listed in `requirements.txt`

### Installation

```bash
pip install -r requirements.txt
```

> **Note:** `persiantools` is only required if you plan to use the Jalali
> version (`ppl.py`). If you only need the Gregorian version
> (`ppl_gregorian.py`), you can skip installing `persiantools`.

---

## ⚙️ Configuration

Before running either script, open it and edit the **CONFIGURATION**
section at the top of the file. Both scripts use the same configuration
options.

### 1. Setting the source path

Set `source_dir` to the folder containing the files you want to sort:

```python
source_dir = "E:/Photos"
```

> On Windows, use forward slashes (`/`) or double backslashes (`\\`).
> On Linux/macOS, use a standard path such as `/home/user/Photos`.

### 2. Setting the output path (optional)

Set `output_dir` to the folder where sorted subfolders should be created:

```python
output_dir = "E:/SortedPhotos"
```

If left empty (`""`), a `Sorted` folder will automatically be created
inside `source_dir`.

### 3. Choosing which file formats to sort

Edit the `FILE_EXTENSIONS` tuple to add or remove file types. Extensions
must be lowercase and include the leading dot:

```python
FILE_EXTENSIONS = (
    '.jpg', '.jpeg', '.png', '.mp4', '.mov',
    '.avi', '.mkv', '.ts', '.vob', '.mpg',
    '.mp3', '.bmp'
)
```

For example, to only sort JPG and MP4 files:

```python
FILE_EXTENSIONS = ('.jpg', '.jpeg', '.mp4')
```

---

## ▶️ Usage

### Using the Jalali (Persian) version

Use this version if you want your folders named according to the
Persian calendar (e.g. `1403-05`):

```bash
python ppl.py
```

### Using the Gregorian version

Use this version if you want your folders named according to the
standard international calendar (e.g. `2024-08`):

```bash
python ppl_gregorian.py
```

Both scripts will:

1. Scan `source_dir` for matching files
2. Determine each file's date (EXIF date or modified date)
3. Convert the date to the selected calendar system
4. Create a folder named `YEAR-MONTH` inside the output directory
5. Move the file into that folder

---

## 📁 Example Output Structure

**Jalali version (`ppl.py`):**
```
Sorted/
├── 1403-01/
│   ├── photo1.jpg
│   └── video1.mp4
├── 1403-02/
│   └── photo2.png
└── UnknownDate/
    └── unknown_file.bmp
```

**Gregorian version (`ppl_gregorian.py`):**
```
Sorted/
├── 2024-03/
│   ├── photo1.jpg
│   └── video1.mp4
├── 2024-04/
│   └── photo2.png
└── UnknownDate/
    └── unknown_file.bmp
```

---

## ⚠️ Notes

- Files are **moved**, not copied — make sure you have a backup before
  running either script on important data.
- Non-image files (videos, audio) do not contain EXIF data, so their
  **last modified date** is used instead.
- Running a script without setting `source_dir` will print a warning
  and exit safely without making any changes.
- Only run **one** script on a given `source_dir` at a time — running
  both against the same folder will split your files into two separate
  date-format schemes.

---

## 📄 License

This project is free to use and modify for personal purposes.
