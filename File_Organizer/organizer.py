import os
import shutil

print("AUTOMATED FILE ORGANIZER")
print("-" * 40)

source_folder = input("Enter folder path to organize: ")

if not os.path.isdir(source_folder):
    print("Folder does not exist!")

else:
    print("Folder found successfully!")

    file_types = {
        "Documents": [".pdf", ".doc", ".docx", ".txt"],
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Videos": [".mp4", ".mkv", ".avi"],
        "Archives": [".zip", ".rar"],
        "Code": [".py", ".java", ".cpp"]
    }

    for folder in file_types:
        folder_path = os.path.join(source_folder, folder)
        os.makedirs(folder_path, exist_ok=True)

    print("Category folders created successfully!")

    moved_count = 0
    error_count = 0

    for entry in os.scandir(source_folder):
        if entry.is_file():
            filename = entry.name
            extension = os.path.splitext(filename)[1].lower()

            for folder, extensions in file_types.items():
                if extension in extensions:
                    destination = os.path.join(
                        source_folder, folder, filename
                    )

                    # Handle duplicate filenames
                    name, ext = os.path.splitext(filename)
                    counter = 1

                    while os.path.exists(destination):
                        new_filename = f"{name}_{counter}{ext}"
                        destination = os.path.join(
                            source_folder, folder, new_filename
                        )
                        counter += 1

                    try:
                        shutil.move(entry.path, destination)
                        print(f"Moved: {filename} -> {folder}")
                        moved_count += 1

                    except (FileExistsError, PermissionError, OSError) as e:
                        print(f"Error moving {filename}: {e}")
                        error_count += 1

                    break

    print("\n" + "=" * 40)
    print("FILE ORGANIZATION SUMMARY")
    print("=" * 40)
    print("Total files moved:", moved_count)
    print("Total errors:", error_count)
    print("Organization completed!")