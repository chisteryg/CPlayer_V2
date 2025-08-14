import sys
from pprint import pprint

from PySide6.QtCore import Qt, QObject, QTimer, Slot, Signal
from PySide6.QtGui import QGuiApplication, QIcon
from PySide6.QtWidgets import QWidget, QDialog, QApplication

from tools.NeteaseCloudMusic_API.httpx_api_v3 import NeteaseCloudMusicAPI_V3
from ui.tools.requester_thread import Spider
from ui.tools.sub_ui_v2.login import Ui_login


class LoginPage(QDialog, Ui_login):
    loginSuccess = Signal(dict)

    def __init__(self, parent: QObject = None, cloud: NeteaseCloudMusicAPI_V3 = None):
        super().__init__()

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # 无边框设置
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # 取消注释，启用透明背景
        self.setupUi(self)
        self.setModal(True)
        self.parent = parent
        self.cloud = cloud

        self.setWindowTitle("CPlayer_Login")
        path = './ui/tools/resource/icon/page/user.png'
        icon = QIcon(path)
        self.setWindowIcon(icon)

        self.move_to_center()

        # 验证码等待计时器
        self.timer = QTimer()
        self.timer.setTimerType(Qt.TimerType.PreciseTimer)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.captcha_wait_reduce)
        self.wait_s = 60

        # 子线程
        self.get_captcha_thread = None
        self.captcha_login_thread = None
        self.spider_thread = None

        self.show()

    def close(self):
        # 关闭时销毁对象
        self.setParent(None)
        self.deleteLater()
        if self.parent != None:
            self.parent.loginpage = None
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

    @Slot()
    def on_get_captcha_btn_clicked(self):
        # 获取验证码按钮点击
        self.msg_lab.setText('')
        self.get_captcha()

    def spider(self, spider_type: int, data: dict, func):
        # 通过子线程爬取数据，
        try:
            if self.spider_thread == None:
                self.spider_thread = Spider(spider_type=spider_type, cloud=self.cloud, data=data)
                self.spider_thread.get_data_finished.connect(func)
                self.spider_thread.finished.connect(self.destory_spider_thread)
                self.spider_thread.start()
            else:
                print('爬虫线程繁忙')
        except Exception as e:
            print(e)
            self.destory_spider_thread()
        return

    def destory_spider_thread(self):
        # 销毁爬虫线程
        try:
            self.spider_thread.setParent(None)
            self.spider_thread.destory()
        except Exception as e:
            print(e)
        finally:
            self.spider_thread = None
        return

    def get_captcha(self):
        # 获取验证码
        phone_number = self.phone_num_lineEdit.text()
        if phone_number.isdigit() and len(phone_number) == 11:
            # 输入格式正确
            data = {
                'phone_number': phone_number,
            }
            self.spider(spider_type=Spider.GetCaptcha, data=data, func=self.captcha_wait)
            # self.get_captcha_thread = GetCaptcha(self.cloud, phone_number)
            # self.get_captcha_thread.get_captcha_finished.connect(self.captcha_wait)
            # self.get_captcha_thread.finished.connect(self.get_captcha_thread.deleteLater)
            # self.get_captcha_thread.start()
        else:
            self.msg_lab.setText('手机号有误')
            print('手机号有误')
        return

    def captcha_wait(self, captcha):
        # 获取验证码成功，等待一分钟
        pprint(captcha)

        self.wait_s = 60
        self.get_captcha_btn.setEnabled(False)
        self.timer.start()
        return

    def captcha_wait_reduce(self):
        # 等待减少1s
        if self.wait_s == 0:
            self.timer.stop()
            self.get_captcha_btn.setEnabled(True)
            self.get_captcha_btn.setText('获取验证码')
            return
        self.get_captcha_btn.setText(f'{self.wait_s}s')
        self.wait_s -= 1
        return

    @Slot()
    def on_login_btn_clicked(self):
        # 登录按钮点击
        self.msg_lab.setText('')
        self.captcha_login()

    def captcha_login(self):
        # 通过手机号和验证码登录
        # 获取手机号和验证码
        phone_number = self.phone_num_lineEdit.text()
        captcha_number = self.captcha_lineEdit.text()
        if phone_number.isdigit() and len(phone_number) == 11 and captcha_number.isdigit() and len(captcha_number) == 4:
            # 输入格式正确
            data = {
                'phone_number': phone_number,
                'captcha_number': captcha_number,
            }
            self.spider(spider_type=Spider.CaptchaLogin, data=data, func=self.captcha_login_info)

            # self.captcha_login_thread = CaptchaLogin(self.cloud, phone_number, captcha_number)
            # self.captcha_login_thread.captcha_login_finished.connect(self.captcha_login_info)
            # self.captcha_login_thread.finished.connect(self.captcha_login_thread.deleteLater)
            # self.captcha_login_thread.start()
        else:
            self.msg_lab.setText('输入有误')
            print('输入有误')
        return

    def captcha_login_info(self, login_info):
        # 登录状态
        if login_info != None and login_info != '':
            # 登录成功
            print('登录成功')
            self.loginSuccess.emit(login_info)
            self.close()
        else:
            self.msg_lab.setText('登录失败，请检查网络和验证码')
        return


if __name__ == '__main__':
    app = QApplication(sys.argv)
    cloud = NeteaseCloudMusicAPI_V3()
    window = LoginPage(None, cloud)

    window.show()
    sys.exit(app.exec())
