import numpy as np
import pandas as pd
import matplotlib.patches as mpatches
from shapely.geometry import Point
import cartopy.crs as ccrs
import geopandas as gpd
import matplotlib.transforms as transforms
from models import custom_shape

class Typhoon:

    WEAK_COLOR="blue"
    STRONG_COLOR="yellow"
    INTENSE_COLOR="red"

    def __init__(self):
        self.current_track=0
        self.tracks = []
        self.angle = 0


    def set_track_data(self, name, df: pd.DataFrame):
        self.df = df
        self.name = name

        self.typhoon_tracks = {}

    def get_track_info(self, index):
        if index > 0 and index < len(self.df):
            return self.df.iloc[index]
        return self.df.iloc[0]

    # plots all tracks
    def plot(self, ax):
        self.current_track=0
        self.clear(ax)
        for index, row in self.df.iterrows():
            if(index <=1):
                continue
            if("TOKYO_WIND" not in self.df.columns):
                continue
            
            if(pd.notna(row["LON"]) & pd.notna(row["LAT"])):
                clr = "white"
                if(pd.notna(row["TOKYO_WIND"])):
                    clr = self.WEAK_COLOR if row["TOKYO_WIND"] < 65 else self.STRONG_COLOR if row["TOKYO_WIND"] < 120 else self.INTENSE_COLOR

                circle = mpatches.Circle(
                    (row["LON"], row["LAT"]), 
                    radius=0.25, 
                    facecolor=clr, 
                    edgecolor='navy', 
                    linewidth=0.1, 
                    animated=True)
                ax.add_patch(circle)
                self.tracks.append(circle)


                self.typhoon_tracks[circle] = row["ISO_TIME"]

    # plot currently observed track
    def plot_current_position(self, ax, new_track, gdf):
        self.center = (new_track['LON'], new_track['LAT'])
        point = Point(self.center[0], self.center[1])

        gdf_projected = gdf.to_crs(epsg=32651)
        point_projected = gpd.GeoSeries(
            [point], crs=gdf.crs
        ).to_crs(epsg=32651).iloc[0]

        # 10 km detection radius
        detection_range = point_projected.buffer(10000)

        matches = gdf_projected[
            gdf_projected.geometry.intersects(detection_range)
        ]


        if not matches.empty:
            print("Inside:", matches.iloc[0]["NAME_1"])
        else:
            print("Outside all provinces")

        scale = 1
        vertices = np.array(custom_shape.typhoon_shape)
        width_km = 300
        print(('TOKYO_WIND' in new_track)==True)
        if(('TOKYO_WIND' in new_track)==True | ('TOKYO_PRES' in new_track)==True):
            if(pd.notna(new_track["TOKYO_WIND"]) & pd.notna(new_track["TOKYO_PRES"])):
                width_km = self.calculate_typhoon_width(
                    wind_speed= new_track['TOKYO_WIND'],
                    pressure= new_track['TOKYO_PRES']
                )
        # Scale shape to desired width
        original_width = np.ptp(vertices[:, 0])
        scale = width_km / original_width

        vertices = vertices * scale

        lon, lat = self.center
        # Convert kilometer offsets to degrees
        offset_vertices = [
            (
                lon + x / (111.32 * np.cos(np.radians(lat))),
                lat + y / 111.32
            )
            for x, y in vertices
        ]

        center = np.mean(offset_vertices, axis=0)
        self.angle-=20
        rotation = transforms.Affine2D().rotate_deg(45)
        rotation = (
            transforms.Affine2D()
            .translate(-center[0], -center[1])
            .rotate_deg(self.angle)
            .translate(center[0], center[1])
        )

        rotated_vertices = rotation.transform(offset_vertices)

        current_track = mpatches.Polygon(
            rotated_vertices,
            closed=True,
            edgecolor='blue',
            facecolor='blue',
            alpha=0.5,
            linewidth=2,
            transform=ccrs.PlateCarree(),
            animated=True
        )

        ax.add_patch(current_track)
        ax.draw_artist(current_track)

        track_label = ax.text(
            new_track['LON'], new_track['LAT'],
            new_track['ISO_TIME'],
            transform=ccrs.PlateCarree(),
            fontsize=12,
            color='red',
            zorder=100
        )
        ax.draw_artist(track_label)

    # this is not accurate, this is only for visualization
    def calculate_typhoon_width(self, wind_speed, pressure):
        min_width = 100
        max_width = 500

        # Normalize wind speed (example range: 30–250 km/h)
        wind_factor = np.clip((wind_speed - 30) / (250 - 30), 0, 1)

        # Normalize pressure (lower pressure = stronger typhoon)
        pressure_factor = np.clip((1010 - pressure) / (1010 - 870), 0, 1)

        intensity = (wind_factor + pressure_factor) / 2

        return min_width + intensity * (max_width - min_width)

    def get_peak_wind(self):
        if("TOKYO_WIND" in self.df.columns):
            return self.df["TOKYO_WIND"][2::].max()
        return "No data"

    def clear(self, ax):
        for x in self.tracks:
            x.remove()
        self.tracks.clear()
        self.typhoon_tracks.clear()

