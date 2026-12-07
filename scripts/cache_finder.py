import os
import sys
import shutil

# This script searches through all folders and subfolders
# and copies cache related files into one output folder.
# Syntax to run:
# python3 cache_finder.py <inputfolder> <outputfolder>


# Check if user gave correct arguments
# sys.argv[0] is the name of the script (cache_finder.py)
# sys.argv[1] is the input folder
# sys.argv[2] is the output folder
if len(sys.argv) != 3:
    print("Usage: python3 cache_finder.py <inputfolder> <outputfolder>")
    sys.exit()

# Input folder to search
input_folder = sys.argv[1]

# Output folder where found files will be copied
output_folder = sys.argv[2]

# Create output folder if it does not exist
if not os.path.exists(output_folder):
    os.mkdir(output_folder)

# Keywords we are looking for
# If a filename contains one of these words,
# We treat it as possible cache data
keywords = ["cache", "thumb", "imgcache", "thumbnail"]

print("\nSearching for cache related files...\n")

#Count for counting number of cache file finds
found_count = 0

# os.walk goes through every folder and subfolder automatically
for folder, subfolders, files in os.walk(input_folder):

    # Loop through every file in current folder
    for filename in files:

        # First we convert current filename to lowercase
        # So CACHE, Cache, cache all will work the same
        filename_lower = filename.lower()

        # Check if current filename contains any words from our keywords list
        # any() goes through each keyword one by one and asks:
        # "is 'cache' in the filename?" if yes? stop and return True
        # "is 'thumb' in the filename?" if yes? stop and return True
        # and so on
        # Although if none of them match, it returns False.
        is_cache = any(keyword in filename_lower for keyword in keywords)

        # Only continues if cache keyword is found
        if is_cache:
            # os.path.join() creates a full file path by combining
            # the folder path plus the filename 
            source = os.path.join(folder, filename)

            # Full path where copied file will be saved
            destination = os.path.join(output_folder, filename)
            
            # We will use try and except so that if one file fails 
            # our program would not crash and move to next file
            # e.g. when we dont have permission to access that file
            try:
                # shutil.copy2() copies the file and its metadata
                # into the provided output folder
                shutil.copy2(source, destination)

                # Once copied we will then add one to our counter
                found_count += 1

                print(f"[+] Found: {source}")
                print(f"    Saved: {destination}\n")

            except Exception as error:
                # Here 'error' contains the actual reason why it failed,
                # for example "Permission denied" or "File in use by another program"
                print(f"[!] Could not copy: {source}")
                print(f"    Reason: {error}\n")

# Print the summary
if found_count == 0:
    print("No cache files found.")

else:
    print(f"Total files found: {found_count}")
    print(f"Saved in: {os.path.abspath(output_folder)}")