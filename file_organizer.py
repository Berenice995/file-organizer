import os
import shutil

def organize_files(directory_path):
    # 1. Define te folders and what file types go in them
    file_types = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
        'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.csv'],
        'Videos': ['.mp4', '.mov', '.avi', '.mkv'],
        'Audio': ['.mp3', '.wav', '.flac'],
        'Archives': ['.zip', '.rar', '.7z']
    }

    # 2. Check if the directory exists
    if not os.path.exists(directory_path):
        print(f"Error: The directory '{directory_path}' does not exist.")
        return

    # 3. Loop through every file in the directory
    for filename in list(os.listdir(directory_path)):
        file_path = os.path.join(directory_path, filename)

        # Skip folders (we only want to organize files)
        if os.path.isdir(file_path):
            continue

        # Get the file extension (e.g., '.jpg')
        file_ext = os.path.splitext(filename)[1].lower()

        # 4. Figure out which folder it belongs in
        moved = False
        for folder_name, extensions in file_types.items():
            if file_ext in extensions:
                # Create the destination folder if it doesn't exist
                dest_folder = os.path.join(directory_path, folder_name)
                if not os.path.exists(dest_folder):
                    os.makedirs(dest_folder)

                # Move the file
                shutil.move(file_path, os.path.join(dest_folder, filename))
                print(f"Moved: {filename} -> {folder_name}/")
                moved = True
                break

                # If the file type isn't in our list, move it to 'Other'
        if not moved:
            other_folder = os.path.join(directory_path, 'Other')
            if not os.path.exists(other_folder):
                os.makedirs(other_folder)
            shutil.move(file_path, os.path.join(other_folder, filename))
            print(f"Moved: {filename} -> Other/")

if __name__ == "__main__":
    target_directory = "test_folder"
    organize_files(target_directory)