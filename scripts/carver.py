import os
import sys

# This is JPEG CARVER which recovers hidden JPEG images
# from a binary file
#
# Example to run:
# python3 carver.py myfile.bin recovered_images/
#
# It will scan the file for JPEG file_data and save
# each found image into the output folder.
 
 
# First we will check for user input
# sys.argv is a list of parameters typed in the terminal
# sys.argv[0] is the name of the script (carver.py)
# sys.argv[1] is the input file that user provides
# sys.argv[2] is the output folder where recovered images will be saved
if len(sys.argv) != 3:
    print("Usage: python3 carver.py <inputfile> <outputfolder>")
    print("Example: python3 carver.py disk_image.bin recovered/")
    sys.exit(1)

input_file = sys.argv[1]  # taking out input file and storing into a variable
output_folder = sys.argv[2] # taking out output file and storing into a variable

# Checking if the input file does exists
if not os.path.isfile(input_file):
    print(f"Error: Could not find the file '{input_file}' in the current directory.")
    sys.exit(1)

# Create output folder if it exists or not
# If the folder does exist it does not enter the following block
# If it does not exist it creates the folder with the given name in command
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# We then open the input file in "rb" mode
# Here, "r" is for read, "b" is for binary (raw bytes)
# This allows us to search for exact byte patterns inside the file
with open(input_file, "rb") as f:
    file_data = f.read()

# Next we know that the JPEG file begins with FF D8
# And every JPEG file ends with these two bytes FF D9
# These are also called "magic bytes" or "file signatures"
JPEG_START = b'\xff\xd8'
JPEG_END = b'\xff\xd9'

# For counting how many images we find
count = 0
# For positioning when we are scanning the file
scan_position = 0

print(f"\nScanning '{input_file}' for embedded JPEG images...\n")

while True:

    # Now we're inside the file we will first look for starting bytes
    # data.find(pattern, position) searches for 'pattern' with given position
    # Here position is starting position at first so it scans from the start
    # Once it finds it returns the index where it was found,
    # Else if it failes it returns -1, meaning nothing was found.
    start_index  = file_data.find(JPEG_START, scan_position)

    # If no starting bytes are found it breaks out from this loop
    # In short, it means we scanned the whole file
    if start_index  == -1:
        break

    # Once start index is found
    # We search for the end marker of the JPEG file
    end_index  = file_data.find(JPEG_END, start_index )

    # If there is starting bytes but no ending bytes
    # The file could be corrupted so we stop scanning
    if end_index  == -1:
        print("[!] Warning: Found a JPEG start but no end marker. File may be corrupted.")
        break

    # The end marker is 2 bytes long (FF D9), so we add this to our selection as well
    end_index  = end_index  + 2

    # Now we carve out the JPEG bytes from the file data
    # This is done by providing the start index which is starting bytes
    # And end index which is ending bytes of the image 
    jpeg_bytes = file_data[start_index:end_index]

    # Final validation to check for JFIF bytes in our selection
    # This is to verify if the selection is actually a JPEG or not
    # A real JPEG usually contains "JFIF" in the first 50 bytes
    # This helps us skip false positives such as random bytes that look like FF D8
    first_50_bytes = jpeg_bytes[:50]
    is_valid = (b'JFIF' in first_50_bytes)

    if is_valid:
        count += 1

        # Create a file with filename like "recovered_1.jpg", "recovered_2.jpg" and so on
        output_filename = os.path.join(output_folder, f"recovered_{count}.jpg")

        # Once the file is created we just need to write
        # writing the selected bytes to a new file where "wb" is write binary
        with open(output_filename, "wb") as output_file:
            output_file.write(jpeg_bytes)

        # Show the user where we found the image
        # By using hex to show the offset bytes
        print(f"[+] Image #{count} saved as {output_filename}")
        print(f"    Found at: byte {hex(start_index)} to {hex(end_index)}")
  
        # Move our scan position to the ending bytes of the current image
        # We are doing this so that we dont rescan the same image 
        scan_position = end_index

    else:
        # If we find the JPEG start bytes but its not a valid image
        # Skip ahead by 2 bytes and keep looking for another image
        scan_position = start_index  + 2

print(f"\nTotal valid JPEG files recovered: {count}")
print(f"Output saved in folder: {output_folder}")