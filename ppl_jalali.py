import os
import shutil
from PIL import Image
from PIL.ExifTags import TAGS
from datetime import datetime
from persiantools.jdatetime import JalaliDate

# ============================================================
# CONFIGURATION
# ============================================================

# Path to the folder containing the files you want to sort.
# Example (Windows):  "E:/Photos"
# Example (Linux/Mac): "/home/user/Photos"
source_dir = ""

# Path where sorted folders will be created.
# Leave empty to automatically create a "Sorted" folder
# inside source_dir.
output_dir = ""

# File extensions to include when sorting.
# Add or remove extensions as needed (must be lowercase).
FILE_EXTENSIONS = (
    '.jpg', '.jpeg', '.png', '.mp4', '.mov',
    '.avi', '.mkv', '.ts', '.vob', '.mpg',
    '.mp3', '.bmp'
)

# ============================================================


def get_exif_date(image_path):
    try:
        image = Image.open(image_path)
        exif_data = image._getexif()
        if not exif_data:
            return None
        for tag, value in exif_data.items():
            tag_name = TAGS.get(tag, tag)
            if tag_name in ["DateTimeOriginal", "DateTimeDigitized", "DateTime"]:
                return value
    except Exception as e:
        print(f"⚠️ error reading {image_path}: {e}")
    return None


def sort_images_by_date():
    if not source_dir:
        print("⚠️ Please set 'source_dir' in the configuration section before running.")
        return

    target_output_dir = output_dir if output_dir else os.path.join(source_dir, "Sorted")

    if not os.path.exists(target_output_dir):
        os.makedirs(target_output_dir)

    found = False
    print("🔍 searching file in:", source_dir)

    for filename in os.listdir(source_dir):
        if filename.lower().endswith(FILE_EXTENSIONS):
            found = True
            file_path = os.path.join(source_dir, filename)
            print(f"📸 Check File: {filename}")

            date_str = get_exif_date(file_path)

            if date_str:
                try:
                    date_obj = datetime.strptime(date_str, "%Y:%m:%d %H:%M:%S")
                except Exception:
                    date_obj = None
            else:
                timestamp = os.path.getmtime(file_path)
                date_obj = datetime.fromtimestamp(timestamp)

            # Select Folder
            if date_obj:
                jdate = JalaliDate(date_obj)
                folder_name = f"{jdate.year}-{jdate.month:02d}"
            else:
                folder_name = "UnknownDate"

            target_folder = os.path.join(target_output_dir, folder_name)
            os.makedirs(target_folder, exist_ok=True)

            # move File
            shutil.move(file_path, os.path.join(target_folder, filename))
            print(f"✅ moved {filename} → {target_folder}")

    if not found:
        print("⚠️ cant find any file")


if __name__ == "__main__":
    sort_images_by_date()
