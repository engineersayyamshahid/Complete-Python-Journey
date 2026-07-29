# Write a python program to print the content of a directory using the os module.
# Search online for the function which does best.

import os  # Import os module for directory operations

# Define the path ( "." means current directory )
path = "."

# Scan and print directory contents
with os.scandir(path) as entries:
    for entry in entries:
        # Check if the entry is a file
        if entry.is_file():
            print(f"File: {entry.name}")

        # Check if the entry is a folder/directory
        elif entry.is_dir():
            print(f"Folder: {entry.name}")