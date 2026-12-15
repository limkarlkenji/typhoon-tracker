from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QLabel, QSizePolicy
import views.view_utils as view_utils
from models import Typhoon

class ViewCurrentTyphoon():
    def __init__(self):
        super().__init__()
        self.typhoon_data : Typhoon | None = None
        self.typhoon_name : QLabel | None = QLabel()
        self.__lbl_local_name : QLabel | None = QLabel()
        self.__lbl_max_speed : QLabel | None = QLabel()
        self.__lbl_category : QLabel | None = QLabel()
        self.__lbl_time__ : QLabel | None = QLabel()
        self.__lbl_min_pressure : QLabel | None = QLabel()
        self.__lbl_min_speed : QLabel | None = QLabel()
        self.__lbl_track_distance : QLabel | None = QLabel()
        self.__lbl_avg_speed : QLabel | None = QLabel()
        self.root = None

    def create(self):
        self.root, gb_typhoon_details_layout = view_utils._create_container("Details")
        self.typhoon_name.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)

        gb_typhoon_details_layout.addWidget(self.typhoon_name)
        gb_typhoon_details_layout.addWidget(self.__lbl_max_speed)
        gb_typhoon_details_layout.addWidget(self.__lbl_category)
        gb_typhoon_details_layout.addWidget(self.__lbl_time__)
        gb_typhoon_details_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        return self

    def _set_typhoon(self, typhoon : Typhoon):
        self.typhoon_data = typhoon

    def update_details(self):
        if(self.typhoon_data is not None):
            self.typhoon_name.setText(self.typhoon_data.name)

    def update_typhoon_details(self, peak_speed):
        self.__lbl_max_speed.setText(f"{peak_speed} kts")