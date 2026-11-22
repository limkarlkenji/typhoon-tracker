from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QVBoxLayout, QGroupBox, QGridLayout, QWidget, QButtonGroup, QRadioButton
from .world_map import WorldMap
import views.view_utils as view_utils
from services.data_loader import DataLoader

class ViewMapViewer(QWidget):
    def __init__(self):
        super().__init__()
        self.world_map = WorldMap()
        self.world_map_canvas = None
        self.radio_group: QGroupBox | None = None

    def create(self, data : DataLoader):
        self.world_map_canvas = self.world_map._create_world_map(data.load_province_borders())

        self.radio_group = self._create_radio_group()
        self.radio_group.setFixedSize(250, 200)
        self.container = QWidget()

        overlay = QVBoxLayout()
        overlay.setContentsMargins(0, 20, 30, 0)
        overlay.addWidget(self.radio_group, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)

        grid_layout = QGridLayout(self.container)
        grid_layout.setContentsMargins(0, 0, 0, 0)
        grid_layout.addWidget(self.world_map_canvas, 0, 0)
        grid_layout.addLayout(overlay,0,0)
        return self, self.container

    def reposition_overlay(self):
        x, y = self.__get_map_top_right()

        margin = 20
        self.radio_group.move(x - self.radio_group.width() - margin,y + margin)

    def _create_radio_group(self):

        radio0 = QRadioButton("None")
        radio1 = QRadioButton("PAR")
        radio2 = QRadioButton("TCAD")
        radio3 = QRadioButton("TCID")

        group = QButtonGroup(self)

        group.addButton(radio0, 0)
        group.addButton(radio1, 1)
        group.addButton(radio2, 2)
        group.addButton(radio3, 3)

        group.idClicked.connect(self.__on_radio_changed)

        gb_map_options, gb_map_options_layout = view_utils._create_container("View options")
        gb_map_options_layout.addWidget(radio0)
        gb_map_options_layout.addWidget(radio1)
        gb_map_options_layout.addWidget(radio2)
        gb_map_options_layout.addWidget(radio3)
        gb_map_options_layout.setSizeConstraint(QVBoxLayout.SizeConstraint.SetFixedSize)
        gb_map_options.setStyleSheet("background-color: lightblue;")

        gb_map_options.setStyleSheet("""
            QGroupBox {
                background-color: rgba(255, 255, 255, 120);
                border: 1px solid gray;
                border-radius: 5px;
            }
        """)
        return gb_map_options

    def __on_radio_changed(self, button_id):
        print(f"Selected option: {button_id}")
        self.world_map._update_map(button_id)
    
    def __get_map_top_right(self):

        # Get actual axes position in figure coordinates
        pos = self.world_map.axes.get_position()

        # Convert figure coordinates to canvas pixel coordinates
        renderer = self.world_map_canvas.get_renderer()
        bbox = self.world_map.axes.get_window_extent(renderer)

        # Upper-right corner relative to the canvas
        x = int(bbox.x1)
        y = int(self.world_map_canvas.height() - bbox.y1)

        return x, y