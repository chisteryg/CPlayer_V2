from pprint import pprint

from PySide6.QtCore import QThread, Signal, QRunnable, Slot

# from main_v2 import MainPage
from tools.NeteaseCloudMusic_API.httpx_api_v3 import NeteaseCloudMusicAPI_V3


class SpiderSignal(QThread):
    get_data_finished = Signal(dict)


# class Spider(QThread):
class Spider(QRunnable):
    # 获取验证码
    get_data_finished = Signal(dict)

    def __init__(self, spider_type: int, cloud: NeteaseCloudMusicAPI_V3, data: dict):
        super().__init__()
        self.spider_type = spider_type
        self.cloud = cloud
        self.data = data
        self.signal = SpiderSignal()


    @Slot()
    def run(self):
        result = {}
        if self.spider_type == self.GetCaptcha:
            result = self.get_phone_captcha(self.data)
        elif self.spider_type == self.CaptchaLogin:
            result = self.captcha_login(self.data)
        elif self.spider_type == self.Logout:
            result = self.logout()
        elif self.spider_type == self.RecommandPlaylist:
            result = self.recommend_playlist(self.data)
        elif self.spider_type == self.PlaylistSongs:
            result = self.playlist_songs(self.data)
        elif self.spider_type == self.RecommandMusic:
            result = self.recommend_music()
        elif self.spider_type == self.SearchSongs:
            result = self.search(self.data)
        elif self.spider_type == self.DownloadMusicMP3:
            result = self.download_song_mp3(self.data)
        elif self.spider_type == self.DownloadMusicFlac:
            result = self.download_song_flac(self.data)
        elif self.spider_type == self.NetWorkTest:
            result = self.network_test()
        elif self.spider_type == self.LoadCookies:
            result = self.load_cookies()
        self.signal.get_data_finished.emit(result)
        # self.finished.emit()
        return

    def get_phone_captcha(self, data: dict):
        # 获取手机号登录验证码
        result = {}
        try:
            phone_number = data['phone_number']
            result = self.cloud.get_phone_captcha(phone_number=phone_number)['data']
        except Exception as e:
            print(e)
            print('获取验证码失败，，，')
        return result

    def captcha_login(self, data: dict):
        # 验证码登录
        result = {}
        try:
            phone_number = data['phone_number']
            captcha = data['captcha_number']
            result = self.cloud.login_phone_captcha(phone_number=phone_number, captcha=captcha)['data']
        except Exception as e:
            print(e)
            print('验证码登录爬取失败，，，')
        return result

    def logout(self):
        # 验证码登录
        result = {}
        try:
            logout_info = self.cloud.logout()
            result = logout_info['data']
        except Exception as e:
            print(e)
            print('登出失败，，，')
        return result

    def recommend_playlist(self, data: dict):
        # 验证码登录
        result = {}
        try:
            cat = data['cat']
            page = data['page']
            count = data['count']
            result = self.cloud.recommend_playlist(cat=cat, page=page, count=count)['data']
        except Exception as e:
            print(e)
            print('获取推荐歌单失败，，，')
        return result

    def playlist_songs(self, data: dict):
        # 获取歌单音乐
        result = {}
        try:
            playlist_id = data['playlist_id']
            page = data['page']
            count = data['count']
            result = self.cloud.playlist_songs_info(playlist_id=playlist_id, page=page, count=count)['data']
        except Exception as e:
            print(e)
            print('歌单音乐爬取失败，，，')
        return result

    def recommend_music(self):
        # 日推音乐登录
        result = {}
        try:
            result = self.cloud.recommend_music_info()['data']
        except Exception as e:
            print(e)
            print('日推爬取失败，，，')
        return result

    def search(self, data: dict):
        # 搜索音乐
        result = {}
        try:
            keywords = data['keywords']
            page = data['page']
            count = data['count']
            print(data)
            result = self.cloud.search(keywords=keywords, page=page, count=count)['data']
        except Exception as e:
            print('搜索结果爬取失败，，，')
        return result

    def download_song_mp3(self, data: dict):
        # 下载MP3音乐
        result = {}
        try:
            music_id = data['music_id']
            level = data['level']
            encode_type = data['encode_type']
            result = self.cloud.save_song_mp3(song_id=music_id, level=level, encode_type=encode_type)
            # print(result)
        except Exception as e:
            print(e)
            print('播放音乐爬取失败，，，')
        return result

    def download_song_flac(self, data: dict):
        # 下载MP3音乐
        result = {}
        try:
            pprint(data)
            music_id = data['music_id']
            level = data['level']
            encode_type = data['encode_type']
            result = self.cloud.save_song_flac(song_id=music_id, level=level, encode_type=encode_type)
            # print(result)
        except Exception as e:
            print(e)
            print('下载音乐爬取失败，，，')
        return result

    def load_cookies(self):
        result = {}
        try:
            cloud = self.data['cloud']
            result = cloud.load_cookies()['data']
        except Exception as e:
            print(e)
            print('用户登录检测失败')
        return result

    def network_test(self):
        result = {}
        try:
            result = self.cloud.network_test()
        except Exception as e:
            print(e)
            print('网络检测失败')
        return result

    GetCaptcha = 0
    CaptchaLogin = 1
    Logout = 2
    RecommandPlaylist = 3
    PlaylistSongs = 4
    RecommandMusic = 5
    SearchSongs = 6
    DownloadMusicMP3 = 7
    DownloadMusicFlac = 8
    NetWorkTest = 9
    LoadCookies = 10


class DownloadSpider(QRunnable):
    # 独立下载线程
    def __init__(self, spider_type: int, cloud: NeteaseCloudMusicAPI_V3, data: dict):
        super().__init__()
        self.spider_type = spider_type
        self.cloud = cloud
        self.data = data
        self.signal = SpiderSignal()

    @Slot()
    def run(self):
        result = {}
        if self.spider_type == self.DownloadMusicFlac:
            result = self.download_song_flac(self.data)
        self.signal.get_data_finished.emit(result)
        # self.finished.emit()
        return


    def download_song_flac(self, data: dict):
        # 下载MP3音乐
        result = {}
        try:
            pprint(data)
            music_id = data['music_id']
            level = data['level']
            encode_type = data['encode_type']
            result = self.cloud.save_song_flac(song_id=music_id, level=level, encode_type=encode_type)
            # print(result)
        except Exception as e:
            print(e)
            print('下载音乐爬取失败，，，')
        return result

    DownloadMusicFlac = 8