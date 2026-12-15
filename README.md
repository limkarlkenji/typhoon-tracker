![](track.gif)

# Building the Executable (Windows)

Run the following command in PowerShell from the src directory:

powershell
pyinstaller --clean --noconfirm --onefile --console `
--collect-all geopandas `
--collect-all pyogrio `
--collect-all pyproj `
--collect-all shapely `
--collect-binaries pyogrio `
--add-data "data;data" `
main.py

Notes
--clean: Clears PyInstaller's cached files before building.
--noconfirm: Overwrites existing build files without asking for confirmation.
--onefile: Packages the application into a single executable.
--console: Displays a console window for debugging.
--collect-all geopandas: Includes GeoPandas resources.
--collect-all pyogrio: Includes Pyogrio resources.
--collect-all pyproj: Includes PyProj resources.
--collect-all shapely: Includes Shapely resources.
--collect-binaries pyogrio: Collects Pyogrio binary dependencies.
--add-data "data;data": Includes the entire data folder, including shapefiles, CSV files, Excel files, and other resources.

Output: The executable will be generated in dist/main.exe.

Note: Change --console to --windowed for the final release to hide the console window.

Data Sources
https://gadm.org/download_country.html
https://ncics.org/ibtracs/
https://www.pagasa.dost.gov.ph/