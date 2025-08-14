import sys
from pprint import pprint

from PySide6.QtCore import Qt, QObject, QTimer, Slot
from PySide6.QtWidgets import QWidget, QDialog, QApplication

from tools.NeteaseCloudMusic_API.httpx_api_v3 import NeteaseCloudMusicAPI_V3
from ui.tools.sub_ui_v2.main import Ui_main

from ui.tools.base.movewidget import MoveWidget
from ui.tools.base.animatebar import AnimatedBar


class MainPage(QWidget, Ui_main):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # 无边框设置
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # 取消注释，启用透明背景
        self.setupUi(self)




        self.show()







if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainPage()

    window.show()
    sys.exit(app.exec())
