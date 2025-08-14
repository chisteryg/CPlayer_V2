import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QSystemTrayIcon, QMenu, QMessageBox
)
from PySide6.QtGui import QAction, QIcon, QGuiApplication
from PySide6.QtCore import QEvent, Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tray Example")
        self.setGeometry(300, 300, 400, 300)

        # 创建系统托盘
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setIcon(QIcon("qr.png"))  # 替换为你的图标路径

        # 创建托盘菜单
        tray_menu = QMenu()

        # 添加"恢复"操作
        self.restore_action = QAction("恢复窗口")
        self.restore_action.triggered.connect(self.show_normal)
        tray_menu.addAction(self.restore_action)

        # 添加"退出"操作
        quit_action = QAction("退出")
        quit_action.triggered.connect(app.quit)
        tray_menu.addAction(quit_action)

        self.tray_icon.setContextMenu(tray_menu)

        # 连接托盘图标点击事件
        self.tray_icon.activated.connect(self.tray_icon_activated)
        # 初始显示托盘图标
        self.tray_icon.show()

    def changeEvent(self, event):
        # 当窗口最小化时隐藏任务栏图标
        if event.type() == QEvent.WindowStateChange:
            if self.windowState() & Qt.WindowMinimized:
                self.hide()  # 隐藏主窗口
                self.tray_icon.showMessage(
                    "程序已最小化",
                    "点击托盘图标恢复窗口",
                    QSystemTrayIcon.Information,
                    2000
                )
        super().changeEvent(event)

    def tray_icon_activated(self, reason):
        # 双击托盘图标恢复窗口
        self.show_normal()

    def show_normal(self):
        # 恢复窗口显示
        self.show()
        self.setWindowState(Qt.WindowActive)  # 激活窗口
        self.tray_icon.hide()  # 可选：隐藏托盘图标（根据需求）

    def closeEvent(self, event):
        # 点击关闭按钮时最小化到托盘
        event.ignore()
        self.hide()

    def tray_icon_activated(self, reason):
        # 双击托盘图标恢复窗口
        self.show_normal()

    def show_normal(self):
        # 恢复窗口显示
        self.show()
        self.setWindowState(Qt.WindowActive)  # 激活窗口
        self.tray_icon.hide()  # 可选：隐藏托盘图标（根据需求）


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # 确保应用在任务栏不显示图标
    app.setQuitOnLastWindowClosed(False)

    # 检查系统是否支持托盘
    if not QSystemTrayIcon.isSystemTrayAvailable():
        QMessageBox.critical(None, "系统错误", "系统不支持托盘功能")
        sys.exit(1)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())