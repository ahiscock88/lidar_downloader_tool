@echo off
echo ==========================================
echo   Python to EXE Builder (via PyInstaller)
echo ==========================================
echo.

echo [1/3] Installing PyInstaller...
pip install pyinstaller
echo.

echo [2/3] Building the standalone .exe file...
pyinstaller --onefile --windowed UGRCLidarDownloader.py
echo.

echo [3/3] Moving .exe to current folder and cleaning up...
move dist\UGRCLidarDownloader.exe .
rmdir /S /Q build
rmdir /S /Q dist
del /Q UGRCLidarDownloader.spec
echo.

echo ==========================================
echo   Done! Your .exe is ready in this folder.
echo ==========================================
pause
