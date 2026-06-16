import os
import shutil
import logging
from datetime import datetime

# Configure logging to save operations to a file and output to the console
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("file_automation.log"),
        logging.StreamHandler()
    ]
)

# File categories based on common extensions
EXTENSION_MAPs = {
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx', '.csv'],
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
    'Media': ['.mp3', '.mp4', '.mkv', '.avi', '.mov'],
    'Archives': ['.zip', '.rar', '.tar', '.gz', '.7z'],
    'Scripts': ['.py', '.js', '.html', '.css', '.sh']
}

def organize_directory(target_dir):
    """
    Scans a directory and sorts files into subdirectories based on extension.
    Implements exception handling and logging for every operation.
    """
    # 1. Verify directory existence using OS module
    if not os.path.exists(target_dir):
        logging.error(f"The path '{target_dir}' does not exist.")
        return

    if not os.path.isdir(target_dir):
        logging.error(f"The path '{target_dir}' is a file, not a directory.")
        return

    logging.info(f"Starting automation task in: {target_dir}")
    files_moved = 0

    try:
        # 2. Iterate through files in the directory
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            
            # Skip directories, only process files
            if os.path.isdir(item_path):
                continue
                
            # Extract file extension
            _, ext = os.path.splitext(item.lower())
            
            # Determine destination folder category
            destination_folder = 'Others'
            for category, extensions in EXTENSION_MAPs.items():
                if ext in extensions:
                    destination_folder = category
                    break
            
            # Construct destination directory path
            dest_dir_path = os.path.join(target_dir, destination_folder)
            
            # 3. Create folder safely if it doesn't exist
            try:
                if not os.path.exists(dest_dir_path):
                    os.makedirs(dest_dir_path)
                    logging.info(f"Created new category folder: {destination_folder}")
            except Exception as e:
                logging.error(f"Failed to create folder {destination_folder}: {e}")
                continue

            # 4. Safely move the file with exception handling
            dest_file_path = os.path.join(dest_dir_path, item)
            try:
                shutil.move(item_path, dest_file_path)
                logging.info(f"SUCCESS: Moved '{item}' -> {destination_folder}/")
                files_moved += 1
            except PermissionError:
                logging.error(f"PERMISSION DENIED: Could not move '{item}'. File may be open in another program.")
            except Exception as e:
                logging.error(f"FAILED: Error moving '{item}': {e}")

        logging.info(f"Automation task finished. Total files sorted: {files_moved}")

    except Exception as e:
        logging.critical(f"A critical error occurred during directory scanning: {e}")

if __name__ == "__main__":
    print("--- Python File Automation & Sorting Tool ---")
    # User Input Support
    user_path = input("Enter the absolute path of the directory to clean/sort: ").strip()
    
    # Run the core function
    organize_directory(user_path)
