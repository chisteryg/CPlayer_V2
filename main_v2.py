import json
import os
import sys
import time
from pprint import pprint
import random

from PySide6.QtCore import Qt, QObject, QTimer, Slot, QPropertyAnimation, QEasingCurve, QEvent, QThreadPool
from PySide6.QtGui import QFontDatabase, QIcon, QAction
from PySide6.QtWidgets import QWidget, QApplication, QSystemTrayIcon, QMenu

from tools.NeteaseCloudMusic_API.httpx_api_v3 import NeteaseCloudMusicAPI_V3
from tools.player.palyer import MusicPlayer
from ui.tools.base.animatebar import AnimatedBar
from ui.tools.requester_thread import Spider, DownloadSpider
from ui.tools.sub_ui_v2.main import Ui_main
from ui.tools.subpage_v2.LoginPage import LoginPage
from ui.tools.subpage_v2.LogoutPage import LogoutPage
from ui.tools.subpage_v2.LrcItem import LrcItem
from ui.tools.subpage_v2.MiniPage import MiniPage
from ui.tools.subpage_v2.MusicItem import MusicItem
from ui.tools.subpage_v2.PlaylistItem import PlaylistItem
from ui.tools.subpage_v2.PopupPage import PopupPage
from ui.tools.subpage_v2.SettingsPage import SettingsPage


class MainPage(QWidget, Ui_main):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # 无边框设置
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # 取消注释，启用透明背景
        self.setupUi(self)
        self.setWindowTitle('CPlayer_V2')

        path = './ui/tools/resource/icon/page/CPlayer_2.png'
        icon = QIcon(path)
        self.setWindowIcon(icon)

        self.show()
        self.init_var()

        return

    def init_var(self):
        # 初始化所需变量

        self.resize_flag = False
        self.press_flag = False
        self.cursor_shape_flag = False

        # 爬虫对象
        self.cloud = NeteaseCloudMusicAPI_V3()
        self.download_cloud = NeteaseCloudMusicAPI_V3()
        # 播放模块
        self.player = MusicPlayer(self)
        # 设置字体
        self.loadFont()

        # 音乐信息
        self.data = {
            # 计时器
            'timer': QTimer(),  # 定时器对象
            'now': 0,  # 当前时间
            'duration': 0,  # 总时长

            # 用户信息
            'user_info': {},

            # 设置信息
            'settings': {
                'cache_path': './tmp/',
                'save_path': './music/',
                'auto_play': True,
                'clear_cache': True,
                'db_animated': True,
                'play_quality': 'exhigh',
                'play_type': 'mp3',
                'download_quality': 'exhigh',
                'download_type': 'mp3',
                'cookies': '',
                'repeat': self.RepeatOrder,
            },

            # 推荐歌单
            'playlist': {
                'cat': '',
                '全部': {},
                '流行': {},
                '民谣': {},
                '轻音乐': {},
                '学习': {},
                '运动': {},
                '驾车': {},
            },

            # 歌单音乐信息
            'playlist_songs': {
                'playlist_id': '-1',
            },

            # 搜索内容
            'search': {
                'keywords': '',
            },

            # 推荐音乐
            'recommand_music': {},

            # 当前音乐信息
            'music': {},
            'play_status': self.Stop,

            # 播放列表
            'play_id_list': [],

            # 是否使用托盘
            'tray': False,
        }
        # 设置计时器间隔
        self.data['timer'].setInterval(self.interval)
        # 设置精度为毫秒级
        self.data['timer'].setTimerType(Qt.TimerType.PreciseTimer)
        self.data['timer'].timeout.connect(self.add_time)

        # 是否可创建托盘
        if QSystemTrayIcon.isSystemTrayAvailable():
            self.data['tray'] = True
            self.create_tray()

        # 子页面
        self.loginpage = None
        self.logoutpage = None
        self.settings_page = None
        self.mini_page = None
        self.popup_page = None

        # 爬虫子线程
        self.thread_pool = QThreadPool()  # 创建线程池
        self.thread_pool.setMaxThreadCount(5)  # 设置最大线程数
        self.spider_thread = None
        self.download_thread = None

        # 可视化进度条
        self.animate_bars = []
        for i in range(70):
            self.animate_bars.append(self.findChild(AnimatedBar, f'progressBar_{i + 1}'))

        # 加载cookie
        self.load_cookies()

        # 加载设置信息
        self.load_settings()

        # 滚动区域页面滚动信号（滚动至底部继续加载）
        self.recommend_playlist_scrollArea.verticalScrollBar().valueChanged.connect(self.add_playlist_item)
        self.playlist_music_scrollArea.verticalScrollBar().valueChanged.connect(self.add_playlist_music_item)
        self.search_scrollArea.verticalScrollBar().valueChanged.connect(self.add_search_music_item)

        self.recommend_playlist_btn.click()
        self.style_all_btn.click()
        return

    def close(self):
        self.stop()
        self.save_settings()
        try:
            # 关闭子页面
            if self.loginpage:
                self.loginpage.close()
            if self.logoutpage:
                self.logoutpage.close()
            if self.settings_page:
                self.settings_page.close()
            if self.mini_page:
                self.mini_page.close()
            # 清除缓存文件
            path = self.data['settings']['cache_path']
            if self.data['settings']['clear_cache']:
                self.delete_files_in_folder(path)
        except Exception as e:
            print(e)
        super().close()
        sys.exit(0)
        return

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 用户登录方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    def load_cookies(self):
        # 载入登录信息
        info = self.cloud.load_cookies()['data']
        # self.download_cloud.load_cookies()
        if info:
            # 已登录且cookies未过期，会返回用户信息
            self.set_user_info(info)
            return
        else:
            self.download_cloud.AsyncClient._cookies = self.cloud.AsyncClient._cookies
        # 未登录或cookies过期
        return


    def phone_login(self):
        # 验证码登录页面
        if self.loginpage == None:
            self.loginpage = LoginPage(self, cloud=self.cloud)
            self.loginpage.loginSuccess.connect(self.set_user_info)
        return

    def set_user_info(self, user_info: dict):
        # 登录成功，设置用户信息并关闭窗口
        self.download_cloud.AsyncClient._cookies = self.cloud.AsyncClient._cookies
        self.data['user_info'] = user_info
        self.user_img_btn.setStyleSheet(f'''
        border-image: url('{user_info['img_path']}');
        border-radius: 5px;
        ''')
        self.user_name_lab.setText(user_info['nickname'])
        if self.loginpage:
            self.loginpage.close()
            self.loginpage = None
        return


    def phone_logout(self):
        if self.logoutpage == None:
            self.logoutpage = LogoutPage(self, cloud=self.cloud)
            self.logoutpage.login_lab.setText(f'''用户：{self.data['user_info']['nickname']}''')
            self.logoutpage.user_img_btn.setStyleSheet(
                f'''border-image: url('{self.data['user_info']['img_path']}');''')
            self.logoutpage.logoutSuccess.connect(self.clear_user_info)
        return

    def clear_user_info(self, user_info: dict):
        # 登出成功，清空用户信息并关闭窗口
        self.data['user_info'] = {}
        # self.user_img_btn.setStyleSheet('')
        self.user_img_btn.setStyleSheet(self.qss_user_login)
        self.user_name_lab.setText('未登录')

        self.logoutpage.setParent(None)
        self.logoutpage.close()
        self.logoutpage = None
        return

    @Slot()
    def on_user_img_btn_clicked(self):
        # 左上角登录按钮点击
        if self.data['user_info'] == {}:
            # 未登录，验证码登录
            self.phone_login()
        else:
            # 已登录，展示登出窗口
            self.phone_logout()

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 用户登录方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 设置方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    @Slot()
    def on_settings_btn_clicked(self):
        # 点击展示设置
        if self.settings_page == None:
            self.settings_page = SettingsPage(self, settings=self.data['settings'])
            self.settings_page.settingsSuccess.connect(self.load_settings)
        return

    def load_settings(self):
        # 加载设置信息
        try:
            settings_path = './settings/settings.json'
            if os.path.exists(settings_path):
                # 设置存在
                settings = None
                with open(settings_path, 'r') as f:
                    settings = json.loads(f.read())
                self.data['settings']['cache_path'] = settings['cache_path']
                self.data['settings']['save_path'] = settings['save_path']
                self.data['settings']['auto_play'] = settings['auto_play']
                self.data['settings']['clear_cache'] = settings['clear_cache']
                self.data['settings']['db_animated'] = settings['db_animated']
                self.data['settings']['play_quality'] = settings['play_quality']
                self.data['settings']['play_type'] = settings['play_type']
                self.data['settings']['download_quality'] = settings['download_quality']
                self.data['settings']['download_type'] = settings['download_type']
                self.data['settings']['cookies'] = settings['cookies']
                self.data['settings']['repeat'] = settings['repeat']
        except Exception as e:
            print(e)
        finally:
            self.cloud.set_cache_path(self.data['settings']['cache_path'])
            self.cloud.set_save_path(self.data['settings']['save_path'])
            if self.data['user_info'] == {} and self.data['settings']['cookies'] != '':
                # 未登录时再通过cookie
                self.cloud.set_cookies(self.data['settings']['cookies'])
            if self.data['settings']['repeat'] == self.RepeatOrder:
                self.repeat_btn.setStyleSheet(self.qss_repeat_order)
            elif self.data['settings']['repeat'] == self.RepeatOne:
                self.repeat_btn.setStyleSheet(self.qss_repeat_1)
            elif self.data['settings']['repeat'] == self.RepeatRandom:
                self.repeat_btn.setStyleSheet(self.qss_repeat_random)

        return

    def save_settings(self):
        # 保存设置
        try:
            settings_path = './settings/settings.json'
            if not os.path.exists(settings_path):
                self.generate_dir(settings_path)
            with open(settings_path, 'w') as f:
                f.write(json.dumps(self.data['settings']))
        except Exception as e:
            print(e)

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 设置方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 推荐歌单方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    @Slot()
    def on_recommend_playlist_btn_toggled(self):
        # 推荐歌单点击
        if self.recommend_playlist_btn.isChecked():
            self.content_stackedWidget.setCurrentIndex(0)
        return

    @Slot()
    def on_style_all_btn_toggled(self):
        # 全部风格被点击
        if self.style_all_btn.isChecked():
            # 首先清空歌单
            self.load_playlist('全部')
        return

    @Slot()
    def on_style_popular_btn_toggled(self):
        # 全部风格被点击
        if self.style_popular_btn.isChecked():
            # 首先清空歌单
            self.load_playlist('流行')
        return

    @Slot()
    def on_style_ballad_btn_toggled(self):
        # 民谣风格被点击
        if self.style_ballad_btn.isChecked():
            # 首先清空歌单
            self.load_playlist('民谣')
        return

    @Slot()
    def on_style_light_btn_toggled(self):
        # 轻音乐风格被点击
        if self.style_light_btn.isChecked():
            # 首先清空歌单
            self.load_playlist('轻音乐')
        return

    @Slot()
    def on_style_learn_btn_toggled(self):
        # 学习风格被点击
        if self.style_learn_btn.isChecked():
            # 首先清空歌单
            self.load_playlist('学习')
        return

    @Slot()
    def on_style_sport_btn_toggled(self):
        # 运动风格被点击
        if self.style_sport_btn.isChecked():
            # 首先清空歌单
            self.load_playlist('运动')
        return

    @Slot()
    def on_style_driving_btn_toggled(self):
        # 驾车风格被点击
        if self.style_driving_btn.isChecked():
            # 首先清空歌单
            self.load_playlist('驾车')
        return

    def load_playlist(self, cat: str):
        # 加载指定风格的歌单
        self.clear_playlist_item()
        if self.data['playlist'][cat] == {}:
            # 歌单未加载，加载首页
            self.load_recommand_playlist(cat=cat, page=1)
        else:
            # 歌单已加载，加载其余页
            self.set_playlist_item(self.data['playlist'][cat])
        return

    def add_playlist_item(self):
        bar = self.recommend_playlist_scrollArea.verticalScrollBar()
        if bar != 0 and bar.value() == bar.maximum():
            # 滚动到底部，加载下一页歌单
            cat = self.data['playlist']['cat']
            page = self.data['playlist'][cat]['page'] + 1
            max_page = self.data['playlist'][cat]['max_page']
            if page <= max_page:
                self.load_recommand_playlist(cat=cat, page=page)
        return

    def load_recommand_playlist(self, cat: str, page: int = 1):
        # 加载推荐歌单
        data = {
            'cat': cat,
            'page': page,
            'count': self.PlaylistCount
        }
        self.spider(spider_type=Spider.RecommandPlaylist, func=self.set_playlist_item, data=data)
        return

    def set_playlist_item(self, playlist_info: dict):
        # 加载歌单子项
        if self.data['playlist']['cat'] != playlist_info['cat']:
            # 歌单切换，滚动到顶部
            self.recommend_playlist_scrollArea.verticalScrollBar().setValue(0)
        if playlist_info != None:
            i = self.recommend_playlist_gridLayout.count()
            for key in playlist_info['playlist']:
                item = playlist_info['playlist'][key]
                playlist_item = PlaylistItem(self.recommend_playlist_scrollArea)
                # 设置歌单名称
                playlist_item.set_playlist_name(item['name'])
                # 设置id
                playlist_item.playlist_name_lab.setProperty('list_id', item['id'])
                # 设置歌单图像
                playlist_item.set_img(item['img_path'])
                # 设置id
                playlist_item.set_playlist_id(item['id'])
                # 连接信号load_playlist_songs
                playlist_item.connect_signal(self.load_playlist_songs)
                row = i // self.PlaylistRowCount + 1
                col = i % self.PlaylistRowCount + 1
                self.recommend_playlist_gridLayout.addWidget(playlist_item, row, col)
                i += 1
            # 更新data
            cat = playlist_info['cat']
            self.deep_merge(self.data['playlist'][cat], playlist_info)
            # 设置当前风格
            self.data['playlist']['cat'] = cat
        else:
            self.popup_page = PopupPage(self, {'title': '数据爬取失败', 'info': '获取推荐歌单失败'})
        return

    def clear_playlist_item(self):
        # 清空歌单子项
        playlist_items = self.recommend_playlist_scrollArea.findChildren(PlaylistItem)
        if playlist_items:
            for item in playlist_items:
                self.del_obj(item)
        return

    def destory_recommand_playlist_thread(self):
        # 设置推荐歌单信息子线程为空
        self.recommend_playlist_info_thread = None
        return

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 推荐歌单方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 展示歌单音乐方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    @Slot()
    def on_playlist_music_btn_toggled(self):
        # 歌单音乐按钮
        if self.playlist_music_btn.isChecked():
            self.content_stackedWidget.setCurrentIndex(3)
        return

    def load_playlist_songs(self, playlist_id: str, page: int = 1):
        # 加载指定歌单的音乐
        if page == 1:
            # 加载首页，清空播放列表
            self.clear_play_id_list()

        if playlist_id in self.data['playlist_songs']:
            # 歌单音乐已加载，加载其余页
            if page <= self.data['playlist_songs'][playlist_id]['page']:
                # 当前页数小于已加载页数，直接加载
                songs_info = {
                    'playlist_id': playlist_id,
                    playlist_id: self.data['playlist_songs'][playlist_id]
                }
                self.set_playlist_songs_item(songs_info)
                return

        self.load_playlist_songs_item(playlist_id=playlist_id, page=page)
        return

    def load_playlist_songs_item(self, playlist_id: str, page: int = 1):
        # 加载歌单音乐
        data = {
            'playlist_id': playlist_id,
            'page': page,
            'count': self.MusicCount
        }
        self.spider(spider_type=Spider.PlaylistSongs, func=self.set_playlist_songs_item, data=data)
        return

    def set_playlist_songs_item(self, songs_info: dict):
        # 设置歌单音乐子项
        if self.content_stackedWidget.currentIndex() != 3:
            # 当前展示的不是歌单音乐页面，切换
            self.content_stackedWidget.setCurrentIndex(3)
        if songs_info != None:
            playlist_id = songs_info['playlist_id']
            data = songs_info[playlist_id]
            if self.data['playlist_songs']['playlist_id'] != playlist_id:
                # 当前歌单id不是本次加载的id，修改
                # 清空原歌单音乐
                self.clear_playlist_songs_item()
                # 滚动到顶部
                self.playlist_music_scrollArea.verticalScrollBar().setValue(0)
                # 设置歌单名称
                self.playlist_lab.setText(f'''{data['name']}（{data['songs_count']}首）''')
                # 设置歌单背景
                self.playlist_img_btn.setStyleSheet(f'''border-image: url({data['img_path']});''')
            for item in data['songs'].values():
                music_item = MusicItem(self.recommend_music_scrollArea)
                # 音乐名
                music_item.set_music_name(item['name'])
                # 歌手
                music_item.set_artist_name(item['ar'])
                # 设置图片
                music_item.set_img(item['img_path'])
                # 设置id
                music_item.set_music_id(item['id'])
                if item['vip']:
                    music_item.set_vip()
                music_item.play_btn.leftclick.connect(lambda data: self.download_music(data['music_id']))

                # 如果当前音乐正在播放，则修改图标为暂停
                if self.data['music']:
                    music_id = self.data['music']['song_detail']['id']
                    if item['id'] == music_id:
                        music_item.set_btn_pause()

                # 将音乐id和vip信息添加至列表中
                self.data['play_id_list'].append(
                    [item['id'], item['vip']]
                )

                index = self.playlist_music_verticalLayout.count()
                music_item.count_lab.setText(str(index))
                self.playlist_music_verticalLayout.insertWidget(index - 1, music_item)

            self.deep_merge(self.data['playlist_songs'], songs_info)

        else:
            self.popup_page = PopupPage(self, {'title': '数据爬取失败', 'info': '加载歌单内容失败'})

        return

    def add_playlist_music_item(self):
        # 歌单音乐滑动到底部，加载下一页
        bar = self.playlist_music_scrollArea.verticalScrollBar()
        if bar != 0 and bar.value() == bar.maximum():
            # 滚动到底部，加载下一页歌单音乐
            playlist_id = self.data['playlist_songs']['playlist_id']
            page = self.data['playlist_songs'][playlist_id]['page'] + 1
            max_page = self.data['playlist_songs'][playlist_id]['max_page']
            if page <= max_page:
                self.load_playlist_songs(playlist_id=playlist_id, page=page)
        return

    def clear_playlist_songs_item(self):
        # 清空歌单音乐子项
        playlist_music_items = self.playlist_music_scrollArea.findChildren(MusicItem)
        if playlist_music_items:
            for item in playlist_music_items:
                self.del_obj(item)
        return

    def destory_playlist_songs_info_thread(self):
        # 设置推荐歌单音乐子线程为空
        try:
            self.playlist_songs_info_thread.setParent(None)
            self.playlist_songs_info_thread.deleteLater()
        except Exception as e:
            print(e)
        finally:
            self.playlist_songs_info_thread = None
        return

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 展示歌单音乐方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 搜索音乐方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    @Slot()
    def on_search_btn_toggled(self):
        # 搜索按钮
        if self.search_btn.isChecked():
            self.content_stackedWidget.setCurrentIndex(2)
        return

    @Slot()
    def on_sub_search_btn_clicked(self):
        keywords = self.search_lineEdit.text()
        if keywords and keywords != self.data['search']['keywords']:
            self.load_search_songs(keywords=keywords)
        return

    def load_search_songs(self, keywords: str, page: int = 1):
        # 加载指定歌单的音乐
        if page == 1:
            # 加载首页，清空播放列表
            self.clear_play_id_list()

        if keywords in self.data['search']:
            # 搜索音乐已加载，加载其余页
            if page <= self.data['search'][keywords]['page']:
                # 当前页数小于已加载页数，直接加载
                search_songs_info = {
                    'keywords': keywords,
                    keywords: self.data['search'][keywords]
                }
                self.set_search_songs_item(search_songs_info)
                return

        self.load_search_songs_item(keywords=keywords, page=page)
        return

    def load_search_songs_item(self, keywords: str, page: int = 1):
        # 加载搜索到的音乐
        data = {
            'keywords': keywords,
            'page': page,
            'count': self.MusicCount
        }
        self.spider(spider_type=Spider.SearchSongs, func=self.set_search_songs_item, data=data)
        return

    def set_search_songs_item(self, search_songs_info: dict):
        # 设置搜索音乐子项
        if search_songs_info != None:
            keywords = search_songs_info['keywords']
            data = search_songs_info[keywords]
            if self.data['search']['keywords'] != keywords:
                # 当前歌单id不是本次加载的id，修改
                # 清空原搜索音乐
                self.clear_search_songs_item()
                # 滚动到顶部
                self.playlist_music_scrollArea.verticalScrollBar().setValue(0)
            # 设置关键字，加载数量
            self.search_lab.setText(
                f'''搜索：{search_songs_info['keywords']}，已加载：{len(data['songs_detail'])}/{data['total']}'''
            )
            for item in data['songs_detail'].values():
                music_item = MusicItem(self.search_scrollArea)
                # 音乐名
                music_item.set_music_name(item['name'])
                # 歌手
                music_item.set_artist_name(item['ar'])
                # 设置图片
                music_item.set_img(item['img_path'])
                # 设置id
                music_item.set_music_id(item['id'])
                if item['vip']:
                    music_item.set_vip()
                music_item.play_btn.leftclick.connect(lambda data: self.download_music(data['music_id']))

                # 如果当前音乐正在播放，则修改图标为暂停
                if self.data['music']:
                    music_id = self.data['music']['song_detail']['id']
                    if item['id'] == music_id:
                        music_item.set_btn_pause()

                # 将id添加播放列表
                self.data['play_id_list'].append([item['id'], item['vip']])

                index = self.search_verticalLayout.count()
                music_item.count_lab.setText(str(index))
                self.search_verticalLayout.insertWidget(index - 1, music_item)

            self.deep_merge(self.data['search'], search_songs_info)
        else:
            self.popup_page = PopupPage(self, {'title': '数据爬取失败', 'info': '获取搜索内容失败'})

        return

    def add_search_music_item(self):
        # 歌单音乐滑动到底部，加载下一页
        bar = self.search_scrollArea.verticalScrollBar()
        if bar != 0 and bar.value() == bar.maximum():
            # 滚动到底部，加载下一页歌单音乐
            keywords = self.data['search']['keywords']
            page = self.data['search'][keywords]['page'] + 1
            max_page = self.data['search'][keywords]['max_page']
            if page <= max_page:
                self.load_search_songs(keywords=keywords, page=page)
        return

    def clear_search_songs_item(self):
        # 清空搜索音乐子项
        search_music_items = self.search_scrollArea.findChildren(MusicItem)
        if search_music_items:
            for item in search_music_items:
                self.del_obj(item)
        return

    def destory_search_songs_info_thread(self):
        # 设置推荐歌单音乐子线程为空
        try:
            self.search_songs_info_thread.setParent(None)
            self.search_songs_info_thread.deleteLater()
        except Exception as e:
            print(e)
        finally:
            self.search_songs_info_thread = None
        return

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 搜索音乐方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 推荐音乐方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    @Slot()
    def on_recommend_music_btn_toggled(self):
        if self.recommend_music_btn.isChecked():
            self.content_stackedWidget.setCurrentIndex(1)
            if self.data['recommand_music'] == {}:
                self.load_recommand_music()
        return

    def load_recommand_music(self):
        # 加载推荐音乐
        # 清空播放列表
        self.clear_play_id_list()
        self.spider(spider_type=Spider.RecommandMusic, func=self.set_music_item, data={})
        return

    def set_music_item(self, music_info: dict):
        # 设置推荐音乐子项
        if music_info != None:
            # 获取成功
            for item in music_info.values():
                # item = music_info[key]
                music_item = MusicItem(self.recommend_music_scrollArea)
                # 音乐名
                music_item.set_music_name(item['name'])
                # 歌手
                music_item.set_artist_name(item['ar'])
                # 设置图片
                music_item.set_img(item['img_path'])
                # 设置id
                music_item.set_music_id(item['id'])
                if item['vip']:
                    music_item.set_vip()
                music_item.play_btn.leftclick.connect(lambda data: self.download_music(data['music_id']))

                # 如果当前音乐正在播放，则修改图标为暂停
                if self.data['music']:
                    music_id = self.data['music']['song_detail']['id']
                    if item['id'] == music_id:
                        music_item.set_btn_pause()

                self.data['play_id_list'].append([item['id'], item['vip']])

                index = self.recommend_music_verticalLayout.count()
                music_item.count_lab.setText(str(index))
                self.recommend_music_verticalLayout.insertWidget(index - 1, music_item)
            self.deep_merge(self.data['recommand_music'], music_info)
        else:
            pass
            self.popup_page = PopupPage(self, {'title': '数据爬取失败', 'info': '获取推荐歌单失败'})
        return

    def destory_recommand_music_thread(self):
        # 推荐音乐加载线程置空
        try:
            self.recommend_music_info_thread.setParent(None)
            self.recommend_music_info_thread.deleteLater()
        except Exception as e:
            print(e)
        finally:
            self.recommend_music_info_thread = None
        return

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 推荐音乐方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 下载并播放音乐方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    @Slot()
    def on_playpage_btn_toggled(self):
        if self.playpage_btn.isChecked():
            self.content_stackedWidget.setCurrentIndex(4)
        return

    @Slot(int)
    def on_volume_slider_valueChanged(self, val):
        # 设置音量
        self.player.setVolume(val / 100)
        if val == 0:
            self.volume_btn.setStyleSheet(self.qss_volume0)
        elif val < 50:
            self.volume_btn.setStyleSheet(self.qss_volume1)
        elif val > 50:
            self.volume_btn.setStyleSheet(self.qss_volume2)
        return

    @Slot()
    def on_music_time_slider_sliderReleased(self):
        # 滑块按钮按下，设置滑块至不在实时更新
        val = self.music_time_slider.value()
        self.play_at(val)
        return

    @Slot()
    def on_download_btn_clicked(self):
        # 下载按钮
        if self.data['music']:
            music_id = self.data['music']['song_detail']['id']
            self.download_spider(music_id)

        else:
            self.popup_page = PopupPage(self, {'title': '无法下载', 'info': '音乐未加载，无法下载。'})
        return

    @Slot()
    def on_play_btn_clicked(self):
        # 播放按钮
        if self.data['play_status'] == self.Play:
            self.pause()
        elif self.data['play_status'] == self.Pause or self.data['play_status'] == self.Stop:
            self.play()
        return

    @Slot()
    def on_next_btn_clicked(self):
        # 上一首按钮
        self.next_music(1)
        return

    @Slot()
    def on_prev_btn_clicked(self):
        # 下一首按钮
        self.next_music(-1)
        return

    @Slot()
    def on_repeat_btn_clicked(self):
        # 播放顺序按钮
        if self.data['settings']['repeat'] == self.RepeatOrder:
            # 顺序播放，则设置为单曲循环
            self.data['settings']['repeat'] = self.RepeatOne
            self.repeat_btn.setStyleSheet(self.qss_repeat_1)
        elif self.data['settings']['repeat'] == self.RepeatOne:
            # 单曲循环播放，则设置为随机播放
            self.data['settings']['repeat'] = self.RepeatRandom
            self.repeat_btn.setStyleSheet(self.qss_repeat_random)
        elif self.data['settings']['repeat'] == self.RepeatRandom:
            # 随机播放，则设置为顺序播放
            self.data['settings']['repeat'] = self.RepeatOrder
            self.repeat_btn.setStyleSheet(self.qss_repeat_order)
        return

    def download_music(self, music_id: str):
        # 下载音乐
        if self.data['music']:
            # 如果已当前已加载音乐就是本首音乐，自动播放
            now_music_id = self.data['music']['song_detail']['id']
            if str(music_id) == str(now_music_id):
                self.play_btn.click()
                return


        data = {
            'music_id': music_id,
            'level': self.data['settings']['play_quality'],
            'encode_type': self.data['settings']['play_type'],
        }
        self.spider(spider_type=Spider.DownloadMusicMP3, func=self.set_music, data=data)
        return

    def set_music(self, music_info: dict):
        if music_info != None:
            self.stop()  # 停止
            # 设置名称、歌手、图片
            self.music_name_lab.setText(f'''<b>{music_info['song_detail']['name']}</b>''')
            self.music_name_display_lab.setText(f'''<b>{music_info['song_detail']['name']}</b>''')
            self.artist_lab.setText(music_info['song_detail']['ar'])
            self.music_img_btn.setStyleSheet(f'''border-image: url({music_info['song_detail']['img_path']});''')
            self.player.setMusic(music_info['music_save_path'])
            self.player.setVolume(self.volume_slider.value() / 100)

            self.data['now'] = 0
            self.data['duration'] = music_info['dt']
            self.duration_all_lab.setText(self.trans_time(self.data['duration']))
            self.music_time_slider.setMaximum(music_info['dt'])
            if self.mini_page:
                self.mini_page.set_time(self.trans_time(self.data['duration']))
                self.mini_page.set_music_time_slider_maximum(music_info['dt'])

            self.data['music'] = music_info
            # 设置歌词
            self.set_lyric(music_info)

            self.play()  # 播放
        else:
            self.popup_page = PopupPage(self, {'title': '数据爬取失败', 'info': '音乐加载失败'})

        return

    def set_lyric(self, music_info: dict):
        # 设置歌词
        self.clear_lyric()  # 首先清空歌词

        try:
            lyrics = music_info['song_detail']['lyric']['lyrics']
            if lyrics:
                for time in music_info['song_detail']['lyric']['lyrics']:
                    # 拆分单行歌词的词部分
                    lyric = music_info['song_detail']['lyric']['lyrics'][time]

                    # 生成歌词子项并插入到布局中
                    item = LrcItem(self.lyric_scrollArea)
                    item.set_lrc(lyric)
                    index = self.lyric_verticalLayout.count() - 1
                    self.lyric_verticalLayout.insertWidget(index, item)
                    # 添加到data
                    self.data['music']['lyric'][index] = {'time': time, 'lrc': lyric, 'lrc_item': item}
        except Exception as e:
            # 生成歌词子项并插入到布局中
            time = 0
            lyric = '暂无适配歌词'
            item = LrcItem(self.lyric_scrollArea)
            item.set_lrc(lyric)
            index = self.lyric_verticalLayout.count() - 1
            self.lyric_verticalLayout.insertWidget(index, item)
            # 添加到data
            self.data['music']['lyric'][index] = {'time': time, 'lrc': lyric, 'lrc_item': item}

        return

    def scroll_lrc(self):
        # 滚动歌词
        last_index = self.data['music']['lrc_index']
        index = 0
        for key in self.data['music']['lyric'].keys():
            if self.data['now'] < self.data['music']['lyric'][key]['time']:
                break
            index = key

        if index not in self.data['music']['lyric'].keys():
            return

        if index != last_index:
            # 当前时间已超过下一行时间
            if last_index in self.data['music']['lyric'].keys():
                # 上一行取消样式
                item = self.data['music']['lyric'][last_index]['lrc_item']
                item.reset_highlight()
            if index in self.data['music']['lyric'].keys():
                # 本行设置样式
                item = self.data['music']['lyric'][index]['lrc_item']
                item.set_highlight()
                if self.mini_page:
                    self.mini_page.set_lrc(item.get_lrc())
                # 计算位置
                y_pos = item.y() + item.height() // 2 - self.lyric_scrollArea.height() // 2
                self.animate_scroll(y_pos)
                self.data['music']['lrc_index'] = index

        return

    def animate_scroll(self, target_value, duration: int = 800):
        # 平滑滚动目标至指定位置
        """修复动画存储问题的版本"""
        # print(f'进入滚动动画: {target_value}')
        scroll_bar = self.lyric_scrollArea.verticalScrollBar()

        # 创建并存储动画对象
        self.scroll_animation = QPropertyAnimation(scroll_bar, b"value")
        self.scroll_animation.setDuration(duration)
        self.scroll_animation.setStartValue(scroll_bar.value())
        self.scroll_animation.setEndValue(target_value)
        self.scroll_animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        # 确保动画完成后释放资源
        self.scroll_animation.finished.connect(
            lambda: self.scroll_animation.deleteLater()
        )

        self.scroll_animation.start()
        return

    def clear_lyric(self):
        # 清空歌词
        lrc_items = self.lyric_scrollArea.findChildren(LrcItem)
        if lrc_items:
            for item in lrc_items:
                self.del_obj(item)

        return

    def destory_music_download_thread(self):
        # 下载线程置空
        try:
            self.music_download_thread.setParent(None)
            self.music_download_thread.deleteLater()
        except Exception as e:
            print(e)
        finally:
            self.music_download_thread = None
        return

    def update_animate_bar_value(self, time: int, value_type: str = 'db'):
        # 刷新分贝进度条的值
        # 获取当前时刻分贝、振幅数据
        result = self.player.analyze_audio(time)
        if value_type == 'db':
            # 使用分贝db
            i = 0
            for key in result.keys():
                self.animate_bars[i].setValue(result[key]['db'] * 4)
                i += 1
        else:
            # 使用振幅amplitude
            i = 0
            for key in result.keys():
                self.animate_bars[i].setValue(result[key]['amplitude'] * 4)
                i += 1
        return

    def add_time(self):
        if self.data['now'] >= self.data['duration']:
            self.stop()
            self.auto_next()
            return
        self.data['now'] += self.interval
        # 滚动歌词
        self.scroll_lrc()
        # 设置时间标签
        self.duration_now_lab.setText(self.trans_time(self.data['now']))
        # 设置时间进度条
        self.music_time_slider.setValue(self.data['now'])
        if self.mini_page:
            self.mini_page.set_time(self.trans_time(self.data['now']))
            self.mini_page.set_music_time_slider_value(self.data['now'])
        if self.data['settings']['db_animated']:
            # 如果开启律动，刷新分贝
            self.update_animate_bar_value(self.data['now'])
        return

    def play(self):
        if self.data['music']:
            # 播放音乐
            self.player.play()
            # 设置播放状态为正在播放
            self.data['play_status'] = self.Play
            # 启动定时器
            self.data['timer'].start()
            # # 设置图标为暂停
            self.play_btn.setStyleSheet(self.qss_pause)
            if self.mini_page:
                self.mini_page.set_pause_icon()
            if self.data['music']:
                music_id = self.data['music']['song_detail']['id']
                music_items = self.find_musicitems(str(music_id))
                for music_item in music_items:
                    music_item.set_btn_pause()
        return

    def play_at(self, position: int):
        if self.data['music']:
            self.data['now'] = position
            # 指定位置播放音乐
            self.player.playAt(position)
            # 设置播放状态为正在播放
            self.data['play_status'] = self.Play
            # 设置图标为暂停
            self.play_btn.setStyleSheet(self.qss_pause)
            if self.mini_page:
                self.mini_page.set_pause_icon()
            if self.data['music']:
                music_id = self.data['music']['song_detail']['id']
                music_items = self.find_musicitems(str(music_id))
                for music_item in music_items:
                    music_item.set_btn_pause()

            # 启动定时器
            self.data['timer'].start()
        return

    def pause(self):
        # 播放或暂停音乐
        if self.data['music']:
            # 加载过音乐才可进行
            if self.data['play_status'] == self.Play:
                # 如果当前为播放中，暂停播放
                # 暂停计时器
                self.data['timer'].stop()
                # 停止播放
                self.player.pause()
                self.data['play_status'] = self.Pause
            # 设置图标为播放
            self.play_btn.setStyleSheet(self.qss_play)
            if self.mini_page:
                self.mini_page.set_paly_icon()
            if self.data['music']:
                music_id = self.data['music']['song_detail']['id']
                music_items = self.find_musicitems(str(music_id))
                for music_item in music_items:
                    music_item.set_btn_play()
        return

    def stop(self):
        if self.data['play_status'] == self.Play or self.data['play_status'] == self.Pause:
            # 如果当前处于播放或暂停状态，停止播放音乐
            if self.data['timer'].isActive():
                self.data['timer'].stop()
            # 停止播放
            self.player.stop()
            self.data['play_status'] = self.Stop
        # 当前时间设置为0
        self.data['now'] = 0
        # 滑动条设置0
        self.music_time_slider.setValue(0)
        # 设置滑动条值为0
        self.duration_now_lab.setText('00:00')
        if self.mini_page:
            self.mini_page.set_music_time_slider_value(0)
            self.mini_page.set_time('00:00')

        time.sleep(0.1)

        self.lyric_scrollArea.verticalScrollBar().setValue(0)
        # # 设置图标为播放
        self.play_btn.setStyleSheet(self.qss_play)
        if self.mini_page:
            self.mini_page.set_paly_icon()
        if self.data['music']:
            music_id = self.data['music']['song_detail']['id']
            music_items = self.find_musicitems(str(music_id))
            for music_item in music_items:
                music_item.set_btn_play()
        return

    def auto_next(self):
        # 停止音乐并播放下一首
        if self.data['play_id_list'] and self.data['music']:
            if self.data['settings']['repeat'] != self.RepeatOne:
                # 如果不是单曲循环则播放下一首
                self.next_music()
                return
            # 单曲循环则继续播放本首
            self.play()
        return

    def next_music(self, add: int = 1):
        # 播放下一首音乐
        if self.data['play_id_list'] and self.data['music']:
            # 播放列表不为空
            try:
                index = self.data['play_id_list'].index(
                    [str(self.data['music']['song_detail']['id']), self.data['music']['song_detail']['vip']]
                )
                index += add
                if index < 0:
                    index = len(self.data['play_id_list']) - 1
                elif index >= len(self.data['play_id_list']):
                    index = 0
                if self.data['settings']['repeat'] == self.RepeatRandom:
                    # 随机播放
                    index = random.randint(0, len(self.data['play_id_list']))
            except Exception as e:
                index = 0
                print(e)

            # # 跳过vip
            # old_index = index
            # while True:
            #     if self.data['play_id_list'][index][1]:
            #         # 如果是vip则跳到下一个
            #         index += 1
            #         if index < 0:
            #             index = len(self.data['play_id_list']) - 1
            #         elif index >= len(self.data['play_id_list']):
            #             index = 0
            #     else:
            #         break
            #     if index == old_index:
            #         # 全是vip
            #         pass
            #         break

            # 播放
            music_id = self.data['play_id_list'][index][0]
            self.download_music(music_id)
        return

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 下载并播放音乐方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 播放子页面相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    @Slot()
    def on_mini_btn_clicked(self):
        if self.mini_page == None:
            self.mini_page = MiniPage()

            self.mini_page.set_time(self.duration_now_lab.text())
            self.mini_page.set_music_time_slider_maximum(self.music_time_slider.maximum())
            self.mini_page.set_music_time_slider_value(self.music_time_slider.value())
            self.mini_page.mini_page_close.connect(self.close_mini_page)
            self.mini_page.mini_page_play_at.connect(self.play_at)
            self.mini_page.mini_page_play.connect(lambda: self.play_btn.click())
            if self.data['play_status'] == self.Play:
                self.mini_page.set_pause_icon()
            elif self.data['play_status'] == self.Pause or self.data['play_status'] == self.Stop:
                self.mini_page.set_paly_icon()
            try:
                if self.data['music'] and self.data['music']['lyric']:
                    index = self.data['music']['lrc_index']
                    lrc = self.data['music']['lyric'][index]['lrc']
                    self.mini_page.set_lrc(lrc)
            except Exception as e:
                print(e)
            # self.mini_page.play.connect(self.auto_play)
        else:
            self.mini_page.close()
        return

    def close_mini_page(self):
        # 删除子页面
        if self.mini_page != None:
            self.mini_page = None
        return

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 播放子页面相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 爬虫线程相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    @Slot(int)
    def on_content_stackedWidget_currentChanged(self, page):
        # self.content_stackedWidget.currentChanged
        if page == 0:
            if not self.recommend_playlist_btn.isChecked():
                self.recommend_playlist_btn.setChecked(True)
        elif page == 1:
            if not self.recommend_music_btn.isChecked():
                self.recommend_music_btn.setChecked(True)
        elif page == 2:
            if not self.search_btn.isChecked():
                self.search_btn.setChecked(True)
        elif page == 3:
            if not self.playlist_music_btn.isChecked():
                self.playlist_music_btn.setChecked(True)
        elif page == 4:
            if not self.playpage_btn.isChecked():
                self.playpage_btn.setChecked(True)
        return

    def spider(self, spider_type: int, data: dict, func):
        # 通过子线程爬取数据，
        try:
            # 禁用ui
            self.enable_ui(False)
            if self.spider_thread == None:
                self.spider_thread = Spider(spider_type=spider_type, cloud=self.cloud, data=data)
                self.spider_thread.signal.get_data_finished.connect(func)
                self.spider_thread.signal.get_data_finished.connect(self.destory_spider_thread)
                self.thread_pool.start(self.spider_thread)
                print()

                # self.spider_thread.start()
            else:
                self.popup_page = PopupPage(self, {'title': '无法加载', 'info': '线程未释放'})
                print('爬虫线程繁忙')
        except Exception as e:
            print(e)
            self.destory_spider_thread()

        return

    def enable_ui(self, disable: bool = False):
        # 禁用/启用爬虫相关ui
        ui_list = [
            self.user_img_btn,
            self.recommend_playlist_btn,
            self.recommend_music_btn,
            self.playlist_music_btn,
            self.search_btn,
            self.playlist_music_btn,
            self.playpage_btn,
            self.content_stackedWidget,
        ]
        for ui in ui_list:
            ui.setEnabled(disable)
        return

    def destory_spider_thread(self):
        # 销毁爬虫线程
        try:
            self.spider_thread.setParent(None)
            self.spider_thread.deleteLater()
        except Exception as e:
            print(e)
        finally:
            self.spider_thread = None
            self.enable_ui(True)
        return

    def download_spider(self, music_id: str):
        # 通过子线程爬取数据，
        try:
            if self.download_thread == None:
                data = {
                    'music_id': music_id,
                    'level': self.data['settings']['download_quality'],
                    'encode_type': self.data['settings']['download_type'],
                }
                self.download_thread = DownloadSpider(spider_type=Spider.DownloadMusicFlac, cloud=self.download_cloud,
                                                      data=data)
                self.download_thread.signal.get_data_finished.connect(self.download_finish)
                self.download_thread.signal.get_data_finished.connect(self.destory_download_thread)
                self.thread_pool.start(self.download_thread)


                # self.download_thread.start()
            else:
                self.popup_page = PopupPage(self, {'title': '无法加载', 'info': '线程未释放'})
                print('爬虫线程繁忙')
        except Exception as e:
            print(e)
            self.destory_spider_thread()

        return

    def download_finish(self, download_info: dict):
        # 下载完成弹窗提示
        pprint(download_info)
        self.popup_page = PopupPage(
            self,
            {'title': '音乐下载完成',
             'info': f'''{download_info['song_detail']['name']}下载完成，已保存在{download_info['music_save_path']}'''}
        )
        return

    def destory_download_thread(self):
        # 销毁爬虫线程
        try:
            self.download_thread.setParent(None)
            self.download_thread.deleteLater()
        except Exception as e:
            print(e)
        finally:
            self.download_thread = None
        return

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 爬虫线程相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 创建托盘相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    def create_tray(self):
        # 创建系统托盘
        self.tray_icon = QSystemTrayIcon(self)
        path = './ui/tools/resource/icon/page/CPlayer_1.png'
        self.tray_icon.setIcon(QIcon(path))  # 替换为你的图标路径

        # 创建托盘菜单
        tray_menu = QMenu()

        # 添加"恢复"操作
        self.restore_action = QAction("恢复窗口")
        self.restore_action.triggered.connect(self.show_normal)
        tray_menu.addAction(self.restore_action)

        # 添加"退出"操作
        self.quit_action = QAction("退出")
        self.quit_action.triggered.connect(self.close)
        tray_menu.addAction(self.quit_action)

        self.tray_icon.setContextMenu(tray_menu)

        # 连接托盘图标点击事件
        self.tray_icon.activated.connect(self.tray_icon_activated)

    def changeEvent(self, event: QEvent):
        # 当窗口最小化时隐藏任务栏图标并展示托盘
        if event.type() == QEvent.Type.WindowStateChange and self.data[
            'tray'] and self.windowState() == Qt.WindowState.WindowMinimized:
            # 展示托盘
            self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.SplashScreen)
            self.showMinimized()  # 隐藏主窗口
            self.tray_icon.show()
            # self.tray_icon.showMessage(
            #     'CPlayer已最小化',
            #     '点击托盘图标恢复窗口',
            #     QSystemTrayIcon.MessageIcon.Information,
            #     1500
            # )
        super().changeEvent(event)
        return

    def tray_icon_activated(self, reason):
        # # 双击托盘图标恢复窗口
        # if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
        #     print('恢复窗口')
        #     self.show_normal()
        #     self.tray_icon.hide()
        # 单击托盘图标恢复窗口
        self.show_normal()
        return

    def show_normal(self):
        # 恢复窗口显示
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # 无边框设置
        self.showNormal()
        self.setWindowState(Qt.WindowState.WindowActive)  # 激活窗口
        self.tray_icon.hide()  # 可选：隐藏托盘图标（根据需求）
        return

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 创建托盘相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    def clear_play_id_list(self):
        # 清除循环列表
        self.data['play_id_list'] = []
        return

    def find_musicitems(self, music_id: str):
        # 查找所有符合的对象
        musicitems = []
        items = self.findChildren(MusicItem)
        for item in items:
            self.property('music_id')
            if str(item.play_btn.property('music_id')) == music_id:
                musicitems.append(item)
        return musicitems

    def loadFont(self):
        # 加载字体到数据库
        font_id = QFontDatabase.addApplicationFont(self.font_dir)
        if font_id == -1:
            print("字体加载失败！")
            return

        # ============================
        # 2. 获取字体家族名称
        # ============================
        font_families = QFontDatabase.applicationFontFamilies(font_id)
        if not font_families:
            print("未找到有效字体家族")
            return
        return

    def del_obj(self, obj: QObject):
        obj.setParent(None)
        obj.deleteLater()
        return

    def deep_merge(self, original, update):
        """
        递归深度合并两个字典
        :param original: 原始字典（会被修改）
        :param update: 要合并的新字典
        :return: 合并后的字典（原始字典被修改）
        """
        for key, value in update.items():
            # 如果两个值都是字典，则递归合并
            if (key in original and isinstance(original[key], dict)
                    and isinstance(value, dict)):
                self.deep_merge(original[key], value)
            else:
                # 否则直接设置/覆盖值
                original[key] = value
        return original

    def trans_time(self, time):
        # 将毫秒转换为分秒
        total_seconds = int(time) // 1000
        minutes = total_seconds // 60
        seconds = total_seconds % 60

        # 使用 zfill 补零
        return f"{str(minutes).zfill(2)}:{str(seconds).zfill(2)}"

    def delete_files_in_folder(self, folder_path):
        """删除指定文件夹下的所有文件，但保留子文件夹结构"""
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)
            try:
                if os.path.isfile(file_path) or os.path.islink(file_path):
                    os.unlink(file_path)  # 删除文件或符号链接
                # 注意：这里跳过目录，只删除文件
            except Exception as e:
                print(f"删除 {file_path} 失败: {e}")

    def generate_dir(self, dir_name: str):
        # 创建目录
        if not os.path.exists(dir_name):
            os.mkdir(dir_name)
        return

    interval = 100  # 刷新间隔（ms）
    font_dir = './ui/tools/resource/font/ZCOOL_KuaiLe/ZCOOLKuaiLe-Regular.ttf'

    PlaylistCount = 25
    PlaylistRowCount = 5
    MusicCount = 30

    Play = 0
    Pause = 1
    Stop = 2

    RepeatRandom = 0
    RepeatOne = 1
    RepeatOrder = 2

    qss_user_login = '''border-image: url(:/title/ui/tools/resource/icon/title/user.png);'''

    qss_repeat_order = '''border-image: url(:/play/ui/tools/resource/icon/play/repeat_order.png);'''
    qss_repeat_1 = '''border-image: url(:/play/ui/tools/resource/icon/play/repeat_1.png);'''
    qss_repeat_random = '''border-image: url(:/play/ui/tools/resource/icon/play/repeat_random.png);'''

    qss_volume0 = '''border-image: url(:/play/ui/tools/resource/icon/play/volume0.png);'''
    qss_volume1 = '''border-image: url(:/play/ui/tools/resource/icon/play/volume1.png);'''
    qss_volume2 = '''border-image: url(:/play/ui/tools/resource/icon/play/volume2.png);'''

    qss_play = '''border-image: url(:/play/ui/tools/resource/icon/play/play.png);'''
    qss_pause = '''border-image: url(:/play/ui/tools/resource/icon/play/pause.png);'''


if __name__ == '__main__':
    app = QApplication(sys.argv)
    # 确保应用在任务栏不显示图标
    app.setQuitOnLastWindowClosed(False)
    window = MainPage()

    window.show()
    sys.exit(app.exec())
