from PyQt6.QtWidgets import QApplication, QVBoxLayout, QHBoxLayout, QWidget
from PyQt6.QtCore import Qt, QEvent, QObject, QTimer
from .view_record_search import ViewRecordSearch
from .view_typhoon_track import ViewTyphoonTrack
from .view_map_viewer import ViewMapViewer
from .view_current_typhoon import ViewCurrentTyphoon
import models
import services
import utils.helper as helper

class ViewMain(QObject):

    UPDATE_INTERVAL = 1500

    def __init__(self, main_window):
        super().__init__()
        self.__initialized = False
        self.main_window = main_window
        self.data_loader = services.data_loader.DataLoader()

        self.__typhoon : models.Typhoon | None = models.Typhoon()
        self.__typhoon_index : int | None = 1
        self.view_current_typhoon : ViewCurrentTyphoon | None = ViewCurrentTyphoon().create()
        self.view_search : ViewRecordSearch | None = ViewRecordSearch().create()
        self.view_typhoon_tracks : ViewTyphoonTrack | None = ViewTyphoonTrack().create_tracks()
        self.view_map_viewer : ViewMapViewer | None = ViewMapViewer().create(self.data_loader)
        self.__world_map = self.view_map_viewer[0].world_map
        self.main = QWidget()

        self.view_current_typhoon._set_typhoon(self.__typhoon)
        self.view_search._set_search_button_clicked(self.__display_data)

        map_layout = QHBoxLayout()
        map_layout.addWidget(self.view_current_typhoon.root,2)
        map_layout.addWidget(self.view_map_viewer[1],8)

        root_layout = QVBoxLayout()
        root_layout.addLayout(self.view_search.layout,1)
        root_layout.addLayout(map_layout, 7)
        root_layout.addLayout(self.view_typhoon_tracks.layout,2)

        self.main.setLayout(root_layout)

        QApplication.instance().installEventFilter(self)
        cid = self.world_map._canvas.mpl_connect(
            'draw_event',
            self.on_draw
        )
        self.__display_data(2013)

        # Initialize and configure QTimer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.__update_loop)
        self.timer.start(self.UPDATE_INTERVAL)  # Fires every 1000 ms (1 second)

    def __update_loop(self):
        self.plot_typhoon()

            
    @property
    def world_map(self):
        return self.__world_map

    def on_draw(self, event):
        if self.__initialized == True:
            return
        self.world_map.cache_background()
        self.plot_typhoon()
        self.__initialized = True
    
    def __display_data(self, year):
        self.data_loader.load_typhoon_data(year)
        self.world_map.set_typhoon(self.__typhoon)
        self.plot_typhoon()


    # calling this triggers a redraw
    def plot_typhoon(self):
        if(self.data_loader.current_typhoon==None):
            print("no data")
            return

        d1 = list(self.data_loader.current_typhoon.values())[self.data_loader.typhoonIndex]
        self.__typhoon.set_track_data(list(self.data_loader.current_typhoon.items())[self.data_loader.typhoonIndex][0], d1)
        self.__typhoon.plot(self.world_map.axes)
        s = self.__typhoon.get_track_info(self.__typhoon_index)
        self.world_map.set_track(s)
        self.world_map._update_map()

        # updata views
        self.view_current_typhoon.update_details()
        self.view_typhoon_tracks.update_tracks(d1)

    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.MouseButtonPress:
            if obj in (self.view_search.__input_field__, self.view_search.__submit_btn__):
                return super().eventFilter(obj, event)
            focused_widget = QApplication.focusWidget()

            if focused_widget:
                focused_widget.clearFocus()

            self.main_window.setFocus()
        elif event.type() == QEvent.Type.LayoutRequest:
            self.view_map_viewer[0].reposition_overlay()
        elif event.type() == QEvent.Type.KeyPress:
            key_code = event.key()

            if key_code == Qt.Key.Key_Right:
                self.__typhoon_index = 1
                self.data_loader.typhoonIndex += 1 if self.data_loader.typhoonIndex < len(self.data_loader.current_typhoon)-1 else 0
                self.plot_typhoon()
                return True
            elif key_code == Qt.Key.Key_Left:
                self.__typhoon_index = 1
                self.data_loader.typhoonIndex -= 1 if self.data_loader.typhoonIndex > 0 else 0
                self.plot_typhoon()
                return True
            elif key_code == Qt.Key.Key_Up:
                self.__typhoon_index = helper.clamp(self.__typhoon_index+1, 1, len(self.__typhoon.tracks))
                self.plot_typhoon()
                return True
            elif key_code == Qt.Key.Key_Down:
                self.__typhoon_index = helper.clamp(self.__typhoon_index-1, 1, len(self.__typhoon.tracks))
                self.plot_typhoon()
                return True

        return super().eventFilter(obj, event)

    def _set_search_button_clicked(self, method):
        self.submit_btn.clicked.connect(lambda:method(self.input_field.text()))
