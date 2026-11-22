import models
import matplotlib.patches as mpatches
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from theme import COLORS
import numpy as np

class WorldMap:

    def __init__(self):
        self.figure = Figure(figsize=(9,6))
        self.__domain : int = 0
        self.__current_typhoon = None
        self.__current_track = None
        self.axes = self.figure.add_subplot(111, projection=ccrs.PlateCarree())
        self.background = None
        self.bbox = None
        self.track_label = self.axes.text(0,0,'')
        self._canvas = FigureCanvasQTAgg(self.figure)
        self.coords_par = mpatches.Polygon(np.empty((0, 2)), closed=True)

    def _create_world_map(self, gdf):
        self._set_style()
        self.gdf = gdf
        self.axes.set_extent(
            [100, 160, 0, 30],
            crs=ccrs.PlateCarree()
        )
        self.axes.set_position([0.02, 0.02, 0.96, 0.96])
        self.angle = 0
        
        self.bbox = self.axes.bbox
        # Initial background render
        print('pre')
        self.draw_province()
        
        self._canvas.draw()
        return self._canvas

    def cache_background(self):
        print('cache bg')
        self.bbox = self.axes.bbox
        self.background = self._canvas.copy_from_bbox(
            self.bbox
        )


    def set_domain(self, domain):
        pass

    def set_track(self, track):
        self.__current_track = track

    def set_typhoon(self, typhoon):
        self.__current_typhoon = typhoon

    def _update_map(self, domain : int = -1):
        print("updating map")

        if self.background is None:
            return
        self.__domain = domain

        
        self._canvas.restore_region(self.background)
        
        self.drawPar(self.__domain)
        self.axes.draw_artist(self.coords_par)
        
        for patch in self.__current_typhoon.tracks:
            self.axes.draw_artist(patch)

        self.__current_typhoon.plot_current_position(self.axes, self.__current_track, self.gdf)

        self._canvas.blit(self.bbox)
        self._canvas.flush_events()


    def _set_style(self):
        self.axes.add_feature(cfeature.OCEAN, facecolor="#111827")
        self.axes.add_feature(cfeature.LAND, facecolor="lightgray")
        self.axes.add_feature(cfeature.COASTLINE, linewidth=0.8)
        self.axes.add_feature(cfeature.BORDERS, linestyle=":")
        gl = self.axes.gridlines(
            draw_labels=True, 
            color=COLORS["border"], 
            linewidth=0.5, 
            linestyle="--", 
            alpha=0.5,
            x_inline=False,
            y_inline=False,
            rotate_labels=False
        )

        self.axes.set_facecolor(COLORS["primary"])
        
        # Figure background (outside the axes)
        self.figure.patch.set_facecolor(COLORS["primary"])

        # Latitude and longitude label styling
        gl.xlabel_style = {
            "color": COLORS["white"],
            "size": 9,
            "weight": "bold",
            "bbox": {
                "facecolor": COLORS["primary"],
                "edgecolor": COLORS["primary"],
                "boxstyle": "round,pad=0.3",
                "alpha": 1.0
            }
        }

        gl.ylabel_style = {
            "color": COLORS["white"],
            "size": 9,
            "weight": "bold",
            "bbox": {
                "facecolor": COLORS["primary"],
                "edgecolor": COLORS["primary"],
                "boxstyle": "round,pad=0.3",
                "alpha": 1.0
            },
            "rotation": 90
        }

    def get_map_position(self):
        bbox = self.axes.get_position()
        height = self._canvas.height()
        # Convert axes coordinates to canvas coordinates
        x = int(bbox.x0)
        y = int(height - bbox.y1)
        return x, y

    def drawPar(self, domain : int):
        if(domain == -1):
            return
        coords = np.empty((0, 2)) if domain==0 else models.area.PAR_COORDS if domain==1 else models.area.TCAD_COORDS if domain==2 else models.area.TCID_COORDS

        self.coords_par = mpatches.Polygon(
            coords,
            closed=True,
            edgecolor='red',
            facecolor='red',
            alpha=0.15,
            linewidth=2,
            transform=ccrs.PlateCarree(),
            animated=True
        )

        self.axes.add_patch(self.coords_par)


    def draw_province(self):
        self.gdf["geometry"] = self.gdf.geometry.simplify(
                tolerance=0.005,
                preserve_topology=True
            )

        # Plot each province
        self.gdf.plot(
            ax=self.axes,
            facecolor="lightblue",
            edgecolor="black",
            linewidth=0.5,
            transform=ccrs.PlateCarree(),
            antialiased=False
        )

    def draw_province_outline(self): 
        self.boundaries = self.gdf.geometry.boundary
        province = self.gdf.iloc[[2]]

        province.boundary.plot(
            ax=self.axes,
            color="red",
            linewidth=2,
            transform=ccrs.PlateCarree()
        )
