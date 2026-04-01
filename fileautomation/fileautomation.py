import os
import shutil
import logging


logging.basicConfig(filename="log.txt", level=logging.INFO)


def rename_files(path):
    try:
        files = os.listdir(path)
        count = 1

        for f in files:
            old_file = os.path.join(path, f)

            
            if os.path.isfile(old_file):
                ext = os.path.splitext(f)[1]
                new_name = "file" + str(count) + ext
                new_file = os.path.join(path, new_name)

                os.rename(old_file, new_file)

                print(f, "renamed to", new_name)
                logging.info(f + " renamed to " + new_name)

                count += 1

    except Exception as e:
        print("error in renaming")
        logging.error(str(e))



def sort_files(path):
    try:
        files = os.listdir(path)

        for f in files:
            file_path = os.path.join(path, f)

            if os.path.isfile(file_path):
                ext = f.split(".")[-1]

                folder = os.path.join(path, ext)

                if not os.path.exists(folder):
                    os.makedirs(folder)

                shutil.move(file_path, os.path.join(folder, f))

                print(f, "moved to", ext, "folder")
                logging.info(f + " moved to " + ext)

    except Exception as e:
        print("error in sorting")
        logging.error(str(e))


def clean_files(path):
    try:
        files = os.listdir(path)

        for f in files:1
        file_path = os.path.join(path, f)

        if os.path.isfile(file_path):
                if os.path.getsize(file_path) == 0:
                    os.remove(file_path)

                    print(f, "deleted")
                    logging.info(f + " deleted")

    except Exception as e:
        print("error in cleaning")
        logging.error(str(e))



print("File Automation Program")
print("1. Rename Files")
print("2. Sort Files")
print("3. Delete Empty Files")

choice = input("enter your choice: ")
folder = input("enter folder path: ")

if os.path.exists(folder):

    if choice == "1":
        rename_files(folder)

    elif choice == "2":
        sort_files(folder)

    elif choice == "3":
        clean_files(folder)

    else:
        print("wrong choice")

else:
    print("folder not found")