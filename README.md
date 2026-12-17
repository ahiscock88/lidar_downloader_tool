# UGRC Lidar DEM Downloader

A lightweight Python desktop GUI tool for batch-downloading Lidar DEM (Digital Elevation Model) tiles and other raster datasets from the **Utah Geographic Reference Center (UGRC)** [Raster Data Discovery Portal](https://raster.utah.gov/) (or any compatible cloud storage base URL) using a simple CSV file list.

---

## Features

- **Zero External Dependencies:** Built entirely with Python's standard library (`tkinter`, `csv`, `os`, `urllib.request`, `threading`) — no `pip install` required to run.
- **Simple Desktop GUI:** Paste a storage base URL, select your CSV list of tile names, choose a local destination folder, and click **Start Download**.
- **Non-Blocking Downloads:** Uses background threading so the window remains responsive with a live progress bar while downloading large Lidar tiles.
- **Format Agnostic:** Downloads the exact filenames listed in your CSV (`.zip`, `.tif`, `.las`, etc.).
- **One-Click Windows `.exe` Builder:** Includes a `build_exe.bat` script to package the app into a standalone Windows executable using PyInstaller for users without Python installed.

---

## Repository Contents

| File | Description |
| :--- | :--- |
| `UGRCLidarDownloader.py` | Main Python GUI application. |
| `build_exe.bat` | Windows batch script to compile `UGRCLidarDownloader.py` into a standalone `.exe`. |
| `example_tiles.csv` | Sample CSV showing the required format (filenames in Column A, no header). |
| `.gitignore` | Standard ignores for Python, PyInstaller build artifacts, and downloaded raster files. |

---

## Prerequisites

- **Python 3.x** installed on Windows, macOS, or Linux.
  - Download from [python.org](https://www.python.org/downloads/).
  - **Windows users:** Be sure to check **"Add Python to PATH"** during installation.
  - **Linux users:** On some distributions (e.g., Ubuntu/Debian), `tkinter` may need to be installed separately via `sudo apt install python3-tk`.

---

## Step-by-Step Usage Guide

### 1. Generate Your CSV File from UGRC
1. Go to the [UGRC Raster Data Discovery Portal](https://raster.utah.gov/).
2. Use the map tools to draw your area of interest and search for Lidar DEM datasets.
3. Under **Step 4 - Download**, copy the list of individual tile names returned by your search.
4. Paste the tile names into **Column A** of Excel or Google Sheets:
   - **No header row:** Start listing filenames on Row 1.
   - **Include exact file extensions:** UGRC DEM tiles are typically compressed archives (e.g., `12TVK230480.zip`).
   - **Cleanup tip:** If copying directly from the web portal appends file sizes (e.g., `12TVL4925.zip12MB`), type the clean filename (`12TVL4925.zip`) in Column B and press **Ctrl + E** (Excel Flash Fill) to clean the entire column, or use Excel's `CONCAT` function if you need to append `.zip`.
5. Save or export the sheet as a `.csv` file (see `example_tiles.csv`).

### 2. Find the Storage Base URL
1. Back on the [UGRC Raster Data Discovery Portal](https://raster.utah.gov/), go to **Step 3 - Results** and click **More Info** on your desired DEM dataset.
2. Copy the Google Cloud Storage base path link shown in the info window, for example:
   ```text
   https://storage.googleapis.com/state-of-utah-sgid-downloads/lidar/west-east-utah-2022/QL1/DEMs/
   ```

### 3. Run the Downloader
Double-click `UGRCLidarDownloader.py`, or run it from a terminal / command prompt:

```bash
python UGRCLidarDownloader.py
```

In the application window:
1. **Storage Base URL:** Paste the storage path URL copied from UGRC.
2. **Input CSV File:** Click **Browse...** and select your `.csv` file.
3. **Local Storage Folder:** Click **Browse...** and select the destination folder on your computer.
4. Click **Start Download**.

---

## Post-Download Tips (Windows)

### Batch-Extract All `.zip` Files
1. Open the folder containing your downloaded `.zip` files in Windows File Explorer.
2. Click the address bar, type `powershell`, and press **Enter**.
3. Run the following command to extract every `.zip` into its own subfolder:
   ```powershell
   Get-ChildItem -Filter *.zip | ForEach-Object { Expand-Archive -Path $_.FullName -DestinationPath ".\$($_.BaseName)" }
   ```

### Move All Extracted Tiles into a Single Folder
1. In Windows File Explorer, open the folder containing the newly extracted subfolders.
2. In the top-right search bar, type:
   ```text
   kind:= -folder
   ```
3. Press **Ctrl + A** to select all extracted files, then copy or cut and paste them into a single destination folder.

---

## Building a Standalone Windows `.exe`

If you want to distribute this tool to colleagues who do not have Python installed:

1. Ensure `UGRCLidarDownloader.py` and `build_exe.bat` are in the same folder.
2. Double-click `build_exe.bat`.
3. The script will install PyInstaller, compile `UGRCLidarDownloader.exe`, move it into the current folder, and clean up temporary build files.

Alternatively, run manually from Command Prompt:
```cmd
pip install pyinstaller
pyinstaller --onefile --windowed UGRCLidarDownloader.py
```

---

## License

This project is provided as-is for public and geospatial research use. Feel free to adapt it for your own workflows.
