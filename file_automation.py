import os
import shutil
import datetime

# Log file creation
log_file = "automation_log.txt"

def write_log(message):
    with open(log_file, "a") as file:
        file.write(message + "\n")

def organize_files(folder_path):
    try:
        if not os.path.exists(folder_path):
            print("Folder does not exist.")
            return

        files = os.listdir(folder_path)

        folders = {
            "Images": [".jpg", ".png", ".jpeg"],
            "Documents": [".pdf", ".docx", ".txt"],
            "Videos": [".mp4", ".mkv"],
            "Others": []
        }

        for folder in folders:
            folder_full_path = os.path.join(folder_path, folder)
            if not os.path.exists(folder_full_path):
                os.mkdir(folder_full_path)

        for file in files:
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path):
            
                moved = False

                for folder, extensions in folders.items():
                    if any(file.lower().endswith(ext) for ext in extensions):
                        shutil.move(file_path, os.path.join(folder_path, folder, file))
                        write_log(f"{file} moved to {folder}")
                        moved = True
                        break

                if not moved:
                    shutil.move(file_path, os.path.join(folder_path, "Others", file))
                    write_log(f"{file} moved to Others")

        print("Files organized successfully.")

    except Exception as e:
        write_log(f"Error: {str(e)}")
        print("An error occurred. Check log file.")

def main():
    print("=== Python File Automation Script ===")
    folder_path = input("Enter folder path to organize: ")
    organize_files(folder_path)

if __name__ == "__main__":
    write_log(f"\nScript started at {datetime.datetime.now()}")
    main()
    write_log(f"Script ended at {datetime.datetime.now()}")