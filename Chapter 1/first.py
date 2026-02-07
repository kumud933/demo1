import os

def print_directory_contents(path='/'):
    """
    Print the names of files and directories in the given path.
    If no path is given, defaults to current directory.
    """
    try:
        entries = os.listdir(path)
    except FileNotFoundError:
        print(f"Error: The directory '{path}' does not exist.")
        return
    except NotADirectoryError:
        print(f"Error: The path '{path}' is not a directory.")
        return
    except PermissionError:
        print(f"Error: Permission denied to access '{path}'.")
        return

    print(f"Contents of directory '{path}':")
    for entry in entries:
        print(entry)

if __name__ == '__main__':
    # You can pass a path here, or leave blank for current directory
    directory_to_list = input("Enter directory path (or press Enter for current): ").strip()
    if not directory_to_list:
        directory_to_list = '.'
    print_directory_contents(directory_to_list)