import json
import os
import sys
from pprint import pprint

from PySide6.QtCore import Qt, QObject, Slot, Signal, QUrl
from PySide6.QtGui import QGuiApplication, QDesktopServices, QIcon
from PySide6.QtWidgets import QDialog, QApplication, QFileDialog, QRadioButton

from tools.NeteaseCloudMusic_API.httpx_api_v3 import NeteaseCloudMusicAPI_V3

from ui.tools.sub_ui_v2.settings import Ui_settings


class SettingsPage(QDialog, Ui_settings):
    settingsSuccess = Signal(str)

    def __init__(self, parent: QObject = None, settings: dict = {}):
        super().__init__()
        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)  # 保留无边框设置，置顶

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # 无边框设置
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # 取消注释，启用透明背景
        self.setupUi(self)
        self.parent = parent
        self.setModal(True)
        self.settings = settings

        self.load_settings()

        self.setWindowTitle('CPlayer_V2_Settings')
        path = './ui/tools/resource/icon/page/settings.png'
        icon = QIcon(path)
        self.setWindowIcon(icon)



        self.show()

    def close(self):
        # 关闭时销毁对象
        self.setParent(None)
        self.deleteLater()
        if self.parent != None:
            self.parent.settings_page = None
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

    def load_settings(self):
        # 加载设置
        # self.generate_dir(self.settings_dir)
        # settings_path = self.settings_dir + 'settings.json'
        # if os.path.exists(settings_path):
        #     # 设置存在
        #     settings = None
        #     with open(settings_path, 'r') as f:
        #         settings = json.loads(f.read())
        #     self.cache_path_lab.setText(f'''缓存路径：{settings['cache_path']}''')
        #     self.cloud.set_cache_path(settings['cache_path'])
        #     self.save_path_lab.setText(f'''保存路径：{settings['save_path']}''')
        #     self.cloud.set_save_path(settings['save_path'])
        #     self.auto_play_btn.setChecked(settings['auto_play'])
        #     self.clear_cache_btn.setChecked(settings['clear_cache'])
        #     self.db_animate_btn.setChecked(settings['db_animated'])
        #
        #     self.findChild(QRadioButton, f'''play_{settings['play_quality']}_quality_radioButton''').setChecked(True)
        #     self.findChild(QRadioButton, f'''download_{settings['download_quality']}_quality_radioButton''').setChecked(
        #         True)
        #
        #
        #     self.cookies_plainTextEdit.setPlainText(settings['cookies'])
        #     self.cloud.set_cookies(settings['cookies'])
        # else:
        #     # 设置不存在
        #     settings = {
        #         'cache_path': './tmp/',
        #         'save_path': './music/',
        #         'auto_play': True,
        #         'clear_cache': True,
        #         'db_animated': True,
        #         'play_quality': 'exhigh',
        #         'play_type': 'mp3',
        #         'download_quality': 'exhigh',
        #         'download_type': 'mp3',
        #         'cookies': ''
        #     }
        #     self.cache_path_lab.setText(f'''缓存路径：{settings['cache_path']}''')
        #     self.cloud.set_cache_path(settings['cache_path'])
        #     self.save_path_lab.setText(f'''保存路径：{settings['save_path']}''')
        #     self.cloud.set_save_path(settings['save_path'])
        #     self.auto_play_btn.setChecked(settings['auto_play'])
        #     self.clear_cache_btn.setChecked(settings['clear_cache'])
        #     self.db_animate_btn.setChecked(settings['db_animated'])
        #
        #     self.findChild(QRadioButton, f'''play_{settings['play_quality']}_quality_radioButton''').setChecked(True)
        #     self.findChild(QRadioButton, f'''download_{settings['download_quality']}_quality_radioButton''').setChecked(True)
        #     # self.play_exhigh_quality_radioButton.setChecked(True)
        #     # self.download_exhigh_quality_radioButton.setChecked(True)
        #
        #     self.cookies_plainTextEdit.setPlainText(settings['cookies'])
        #     self.cloud.set_cookies(settings['cookies'])
        #     with open(settings_path, 'w') as f:
        #         f.write(json.dumps(settings))
        # # self.settingsSuccess.emit(settings)

        settings = self.settings

        self.cache_path_lab.setText(f'''缓存路径：{settings['cache_path']}''')
        self.save_path_lab.setText(f'''保存路径：{settings['save_path']}''')
        self.auto_play_btn.setChecked(settings['auto_play'])
        self.clear_cache_btn.setChecked(settings['clear_cache'])
        self.db_animate_btn.setChecked(settings['db_animated'])

        self.findChild(QRadioButton, f'''play_{settings['play_quality']}_quality_radioButton''').setChecked(True)
        self.findChild(QRadioButton, f'''download_{settings['download_quality']}_quality_radioButton''').setChecked(
            True)

        self.cookies_plainTextEdit.setPlainText(settings['cookies'])
        return

    def save_settings(self):
        # 保存设置
        settings = {
            'cache_path': self.cache_path_lab.text()[5:],
            'save_path': self.save_path_lab.text()[5:],
            'auto_play': self.auto_play_btn.isChecked(),
            'clear_cache': self.clear_cache_btn.isChecked(),
            'db_animated': self.db_animate_btn.isChecked(),
            'play_quality': self.play_buttonGroup.checkedButton().property('quality'),
            'play_type': self.play_buttonGroup.checkedButton().property('type'),
            'download_quality': self.download_buttonGroup.checkedButton().property('quality'),
            'download_type': self.download_buttonGroup.checkedButton().property('type'),
            'cookies': self.cookies_plainTextEdit.toPlainText()
        }
        self.generate_dir(self.settings_dir)
        settings_path = self.settings_dir + 'settings.json'
        with open(settings_path, 'w') as f:
            f.write(json.dumps(settings))
        self.settingsSuccess.emit(settings)
        self.close()
        return

    def sellect_cache_path(self):
        # 设置缓存路径
        folder_path = QFileDialog.getExistingDirectory(
            self,  # 父窗口
            "选择文件夹",  # 对话框标题
            "./",  # 起始目录（空字符串表示默认目录）
            QFileDialog.Option.ShowDirsOnly  # 只显示文件夹
        )
        if folder_path != None and folder_path != '':
            folder_path += '/'
            self.cache_path_lab.setText(f'''缓存路径：{folder_path}''')
        return

    def sellect_save_path(self):
        # 设置保存路径
        folder_path = QFileDialog.getExistingDirectory(
            self,  # 父窗口
            "选择文件夹",  # 对话框标题
            "",  # 起始目录（空字符串表示默认目录）
            QFileDialog.Option.ShowDirsOnly  # 只显示文件夹
        )
        if folder_path != None and folder_path != '':
            folder_path += '/'
            self.save_path_lab.setText(f'''保存路径：{folder_path}''')
        return

    def open_browser(self, data: dict):
        # 从默认浏览器打开指定链接
        link = data['self'].property('link')
        self.open_url(link)

        return

    def open_url(self, url: str):
        # 指定要打开的URL
        url = QUrl(url)

        # 使用系统默认浏览器打开
        if not QDesktopServices.openUrl(url):
            print("无法打开浏览器！请检查URL或默认浏览器设置")

    def generate_dir(self, dir_name: str):
        # 创建目录
        if not os.path.exists(dir_name):
            os.mkdir(dir_name)
        return

    settings_dir = './settings/'


if __name__ == '__main__':
    app = QApplication(sys.argv)
    settings = {"cache_path": "./tmp/", "save_path": "C:/Users/15114/Music/", "auto_play": True, "clear_cache": True, "db_animated": False, "play_quality": "standard", "play_type": "mp3", "download_quality": "lossless", "download_type": "flac", "cookies": ""}
    window = SettingsPage(None, settings)

    window.show()
    sys.exit(app.exec())
