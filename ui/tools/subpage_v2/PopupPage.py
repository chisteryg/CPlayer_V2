import sys

from PySide6.QtCore import Qt, QObject, Slot
from PySide6.QtGui import QGuiApplication, QIcon
from PySide6.QtWidgets import QDialog, QApplication

from ui.tools.sub_ui_v2.popup import Ui_popup



class PopupPage(QDialog, Ui_popup):

    def __init__(self, parent: QObject = None, infos: dict = {}):
        super().__init__()
        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)  # 保留无边框设置，置顶

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # 无边框设置
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # 取消注释，启用透明背景
        self.setupUi(self)

        path = './ui/tools/resource/icon/page/popup_page.png'
        icon = QIcon(path)
        self.setWindowIcon(icon)
        self.setWindowTitle('CPlayer_V2_Popup')
        self.parent = parent
        self.infos = infos
        self.setModal(True)
        self.set_infos()




        self.show()

    def close(self):
        # 关闭时销毁对象
        self.setParent(None)
        self.deleteLater()
        if self.parent != None:
            self.parent.popup_page = None
        super().close()

    def move_to_center(self):
        # 控件存在的情况下，移动到父控件的中心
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
        return

    @Slot()
    def on_ok_btn_clicked(self):
        self.close()
        return

    def set_infos(self):
        if 'title' in self.infos:
            title = self.infos['title']
            self.set_title(title)
        if 'info' in self.infos:
            info = self.infos['info']
            self.set_info(info)
        return

    def set_title(self, title: str = ''):
        # 设置标题
        self.title_lab.setText(title)
        return

    def set_info(self, info: str = ''):
        # 设置信息
        self.info_lab.setText(info)
        return


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = PopupPage(None, {'title': '你干嘛', 'info': '哈哈哎呦'})

    window.show()
    sys.exit(app.exec())
