# Android Digital Forensics: Deleted Image Recovery

## Overview

This project documents my investigation into recovering permanently deleted images from an Android smartphone.

I used an Honor 7C running Android 8.0 to investigate whether deleted images could still be recovered from the device's storage and application cache files.

I used ADB to extract accessible storage data, Autopsy and HxD to analyse the extracted files, and Foremost for automated file recovery.

I also developed two custom Python scripts to automate JPEG carving and the extraction of cache-related files.

## Investigation

The investigation involved the following steps:

- Created test images on the Android device and permanently deleted them from the Gallery.
- Prepared the device and enabled USB debugging.
- Used ADB to perform logical data extraction from the device.
- Calculated MD5 and SHA256 hashes to help preserve evidence integrity.
- Analysed the extracted data using Autopsy.
- Located the Android Gallery cache file `imgcache.0`.
- Examined the cache file in HxD and identified embedded JPEG data.
- Used Foremost and custom Python scripts to recover image files.

## Tools and Technologies

- **ADB** – Android device communication and logical data extraction.
- **Autopsy** – Forensic examination of extracted storage data.
- **HxD** – Hexadecimal analysis and manual file carving.
- **Foremost** – Automated file carving and image recovery.
- **Python 3** – Custom scripts for JPEG carving and cache extraction.
- **Kali Linux** – Forensic tools and automated recovery.

## Custom Python Scripts

I developed two Python scripts to reduce manual work during the investigation.

### 1. JPEG Carving (`carver.py`)

[View carver.py](scripts/carver.py)

**Purpose:**

This script is used to recover JPEG images from binary or cache files by searching for JPEG signatures such as `FF D8` and `FF D9`.

**What it does:**

- Scans the binary file for JPEG headers and footers.
- Checks for JFIF markers to help validate the extracted image data.
- Extracts embedded JPEG images.
- Saves recovered images into the output folder automatically.

**How to run:**

```bash
python3 scripts/carver.py <inputfile> <outputfolder>
```

**Example:**

```bash
python3 scripts/carver.py imgcache.0 recovered_images/
```

During my investigation, the script successfully recovered 96 JPEG images from the `imgcache.0` file.

### 2. Cache Extraction (`cache_finder.py`)

[View cache_finder.py](scripts/cache_finder.py)

**Purpose:**

This script is used to search through folders and subfolders to find possible cache-related files such as thumbnail and image cache files.

**What it does:**

- Searches all directories and subdirectories.
- Looks for files containing keywords such as `cache`, `thumb`, `imgcache`, and `thumbnail`.
- Copies matching files into the output folder.

**How to run:**

```bash
python3 scripts/cache_finder.py <inputfolder> <outputfolder>
```

**Example:**

```bash
python3 scripts/cache_finder.py sdcard0 output/
```

During my investigation, the script identified and extracted 12 cache-related files from the Android storage data.

## Requirements

- Python 3
- Works on Windows and Linux
- No additional Python packages are required for the two scripts.

The forensic tools used during the wider investigation, such as Autopsy, HxD and Foremost, are separate from the Python script requirements.

## Findings and Results

During the investigation, I found that some deleted images were still present as thumbnail data inside the Android Gallery cache.

The main findings were:

- Located the `imgcache.0` file inside `com.android.gallery3d/cache`.
- Identified JPEG signatures and JFIF markers within the cache file.
- Manually carved image data using HxD.
- Recovered 96 JPEG images using Foremost.
- Recovered deleted test images using my custom Python JPEG carving script.
- Identified and extracted 12 cache-related files using my cache extraction script.

The recovered images included the test bank details image, fake login details image, student ID image and a downloaded image.

## Limitations

The Android device was not rooted, so I could not acquire a complete physical image of the device. Instead, I performed logical extraction using ADB and analysed the accessible storage data.

Another limitation was that most of the recovered images were thumbnail-sized rather than the original full-resolution images. Some recovered files were also corrupted or incomplete due to overwritten cache data.

## Full Research Report

The full report includes the investigation methodology, evidence extraction and preservation, Autopsy analysis, hexadecimal examination, automated recovery, Python scripts and detailed findings.

[**Read the Full Digital Forensic Investigation Report (PDF)**](report/digital-forensic-investigation.pdf)

## Ethical Considerations

This investigation was conducted for educational purposes using a personally owned Android device and test data created specifically for the investigation.

The analysis was performed on extracted copies of the data, with MD5 and SHA256 hashes used to help verify evidence integrity.

## Author

**Saral Bajimaya**
