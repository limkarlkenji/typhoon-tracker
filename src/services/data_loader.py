import pandas as pd
import geopandas as gpd
import cartopy.crs as ccrs
from pathlib import Path
import sys

class DataLoader:

    def __init__(self):
        super().__init__()
        self.current_typhoon = None
        self.typhoonIndex = 0
        self.gdf = None
        self.boundaries = None
        

    def load_typhoon_data(self, year : str):
        file_path = self.resource_path(f"data/typhoons/typhoons_{year}.xlsx")
        if(file_path.is_file()):
            self.current_typhoon = pd.read_excel(file_path, sheet_name=None)
            self.typhoonIndex = 0
        else:
            self.current_typhoon = None
            print("File not found")

    def load_province_borders(self):
        shapefile = self.resource_path(
            "data/gadm41_PHL_shp/gadm41_PHL_1.shp"
        )

        gdf = gpd.read_file(shapefile)
        return gdf


    def resource_path(self, relative_path):
        """Get the correct resource path in development and packaged EXE."""
        if getattr(sys, "frozen", False):
            base_path = Path(sys._MEIPASS)
        else:
            base_path = Path(__file__).resolve().parents[1]

        return base_path / relative_path