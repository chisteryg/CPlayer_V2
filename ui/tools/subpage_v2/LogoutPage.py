import sys
from pprint import pprint

from PySide6.QtCore import Qt, QObject, QTimer, Slot, Signal
from PySide6.QtGui import QGuiApplication, QIcon
from PySide6.QtWidgets import QWidget, QDialog, QApplication

from tools.NeteaseCloudMusic_API.httpx_api_v3 import NeteaseCloudMusicAPI_V3
from ui.tools.requester_thread import Spider
from ui.tools.sub_ui_v2.logout import Ui_logout


class LogoutPage(QDialog, Ui_logout):
    logoutSuccess = Signal(dict)

    def __init__(self, parent: QObject = None, cloud: NeteaseCloudMusicAPI_V3 = None):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # 无边框设置
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # 取消注释，启用透明背景
        self.setupUi(self)
        self.setModal(True)
        self.parent = parent
        self.cloud = cloud

        self.move_to_center()

        self.setWindowTitle("CPlayer_Logout")
        path = './ui/tools/resource/icon/page/user.png'
        icon = QIcon(path)
        self.setWindowIcon(icon)

        # 子线程
        self.logout_thread = None

        self.show()

    def close(self):
        # 关闭时销毁对象
        self.setParent(None)
        self.deleteLater()
        if self.parent != None:
            self.parent.logoutpage = None
        super().close()

    def move_to_center(self):
        # 父控件存在的情况下，移动到父控件的中心
        if self.parent != None:
            x = (self.parent.width() - self.width()) // 2
            y = (self.parent.height() - self.height()) // 2
            x += self.parent.x()
            y += self.parent.y()
            self.move(x, y)
            return

        # 获取主屏幕的几何信息
        screen = QGuiApplication.primaryScreen().geometry()

        # 获取屏幕的宽度和高度
        width = screen.width()
        height = screen.height()

        x = (width - self.width()) // 2
        y = (height - self.height()) // 2
        self.move(x, y)

    @Slot()
    def on_logout_btn_clicked(self):
        # 登出按钮点击
        self.msg_lab.setText('')
        # self.logout_thread = Logout(self.cloud)
        # self.logout_thread.logout_finished.connect(self.logout)
        # self.logout_thread.finished.connect(self.logout_thread.deleteLater)
        # self.logout_thread.start()
        self.logout_thread = Spider(spider_type=Spider.Logout, cloud=self.cloud, data={})
        self.logout_thread.get_data_finished.connect(self.logout)
        self.logout_thread.finished.connect(self.logout_thread.deleteLater)
        self.logout_thread.start()
        return

    def logout(self, logout_info: dict):
        print(logout_info)
        if logout_info != None and logout_info != '':
            self.logoutSuccess.emit(logout_info)
            self.close()
        else:
            self.msg_lab.setText('登出失败，请检查网络')
        return




if __name__ == '__main__':
    app = QApplication(sys.argv)
    cloud = NeteaseCloudMusicAPI_V3()
    window = LogoutPage(None, cloud)

    window.show()
    sys.exit(app.exec())
