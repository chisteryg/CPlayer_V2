# 网易云音乐httpx版接口
import hashlib
import json
import math
import os
import pickle
import sys
import time
from pprint import pprint
import asyncio
from random import randrange
import socket

import httpx
import requests
from Crypto.Cipher import AES

from fake_useragent import UserAgent
from mutagen.easyid3 import EasyID3
from mutagen.flac import FLAC
from mutagen.id3 import ID3
from mutagen.mp3 import MP3

# Windows 兼容性修复
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


class NeteaseCloudMusicAPI_V3:

    def __init__(self):
        self.init_var()
        pass

    def __del__(self):
        # print('析构函数被执行')
        self.async_loop.stop()
        self.async_loop.close()

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        # 异步关闭爬虫客户端
        await self.AsyncClient.aclose()

    # 初始化变量
    def init_var(self):
        # 创建一个异步爬虫对象，AsyncClient类似与session
        self.AsyncClient = httpx.AsyncClient(
            follow_redirects=True,  # 跟随重定向链接
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=50),  # 设置最大连接数量，以及保持活跃的连接数量
        )
        self.headers = {
            'referer': 'https://music.163.com',
            'user-agent': self.random_ua()
        }

        # 创建异步事件循环
        self.async_loop = asyncio.new_event_loop()

        # 网络测试方法使用
        self.test_timeout = 5
        self.test_headers = {
            'User-Agent': self.random_ua()
        }
        return

    def init_client(self):
        # 向163发送一条请求，初步创建client长连接对象
        url = 'https://music.163.com/'
        self.async_function(self.get_url(url))
        self.headers['referer'] = 'https://music.163.com/'

    def async_function(self, function):
        # 执行异步函数并获取结果
        loop = self.async_loop
        task = self.async_loop.create_task(function)
        loop.run_until_complete(task)
        return task.result()

    async def get_url(self, url: str) -> dict:
        """异步get请求单个 URL"""
        try:
            response = await self.AsyncClient.get(url, headers=self.headers, timeout=self.Timeout)
            data = json.loads(response.text)
            # print(f'data: {data}')
            response_data = {
                'status': self.StatusGetError,
                'msg': '爬取失败',
                'original_data': None
            }
            if response.status_code == 200:
                if data['code'] in [200, 201]:
                    response_data['status'] = self.StatusSuccess
                    response_data['msg'] = '接口返回成功'
                    response_data['original_data'] = data
                else:
                    response_data['status'] = self.StatusApiError
                    response_data['msg'] = '接口返回失败'
            return response_data
        except Exception as e:
            print(f'get出现问题：{e}')
            response_data = {
                'status': self.StatusGetError,
                'msg': '爬取失败',
                'exception': str(e),
                'data': None
            }
            return response_data

    async def post_url(self, url: str, data: dict) -> dict:
        """异步post请求单个 URL"""
        try:
            response = await self.AsyncClient.post(url, headers=self.headers, data=data, timeout=self.Timeout)
            data = json.loads(response.text)
            # print(f'data: {data}')
            response_data = {
                'status': self.StatusGetError,
                'msg': '爬取失败',
                'original_data': None
            }
            if response.status_code == 200:
                if data['code'] in [200, 201]:
                    response_data['status'] = self.StatusSuccess
                    response_data['msg'] = '接口返回成功'
                    response_data['original_data'] = data
                else:
                    response_data['status'] = self.StatusApiError
                    response_data['msg'] = '接口返回失败'
            return response_data
        except Exception as e:
            print(f'post出现问题：{e}')
            response_data = {
                'status': self.StatusGetError,
                'msg': '爬取失败',
                'exception': str(e),
                'data': None
            }
            return response_data

    async def async_download_large_file(self, url: str, save_path: str, chunk_size: int = 1024 * 1024):
        """异步流式下载文件"""
        try:
            # 发起流式请求
            async with self.AsyncClient.stream("GET", url) as response:
                response.raise_for_status()  # 检查 HTTP 状态码
                # 获取文件总大小（可选，用于进度条）
                total_size = int(response.headers.get("Content-Length", 0))
                # 分块写入文件
                i = 1
                with open(save_path, "wb") as f:
                    async for chunk in response.aiter_bytes(chunk_size):
                        f.write(chunk)
                        print(len(chunk) * i / total_size)
                        i += 1
                        # print(1024*1024)

                print(f"文件已保存至: {save_path}")
                return save_path
        except httpx.HTTPError as e:
            print(f"请求失败: {str(e)}")
            return False
        except IOError as e:
            print(f"文件写入错误: {str(e)}")
            return False
        except Exception as e:
            print(e)
            return False

    async def get_pic(self, key: str, url: str, size: int = 250) -> list:
        """异步请求单个图片"""
        # 生成图片目录
        self.generate_dir(self.CacheDir)
        try:
            save_path = self.CacheDir + url.split('/')[-1]
            if '?' in save_path:
                save_path = save_path.split('?')[0]
            url = f'{url}?param={size}y{size}'
            response = await self.AsyncClient.get(url, headers=self.headers, timeout=self.Timeout)
            with open(save_path, 'wb') as f:
                f.write(response.content)
            result = [key, save_path]
            return result
        except Exception as e:
            print(e)
            return []

    async def get_pics(self, urls_dict: dict, size: int = 250):
        # 异步批量爬取图片
        '''
        {
            '0': {'url': 'xxxxx'}
        }
        '''
        try:
            result = urls_dict
            task = []
            for key in urls_dict.keys():
                task.append(self.get_pic(key, urls_dict[key]['url'], size))
            results = await asyncio.gather(*task)
            # pprint(result)
            for result1 in results:
                key = result1[0]
                result[key]['save_path'] = result1[1]
                # print(result)
            return result
        except Exception as e:
            print(e)
            return {}

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 推荐音乐相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    def recommend_music_info(self) -> dict:
        # 每日推荐音乐
        url = 'https://music.163.com/api/v3/discovery/recommend/songs'
        result = self.async_function(self.get_url(url=url))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        # 重新构建字典，筛选所需数据
        recommend_music = {}
        # 批量音乐图片url字典
        img_url_dict = {}
        # 接口返回值为200，请求正确，筛选所需数据
        i = 1
        for item in data['data']['dailySongs']:
            # music_id
            music_id = str(item['id'])
            recommend_music[str(i)] = {}
            recommend_music[str(i)]['id'] = music_id
            # 图片地址
            recommend_music[str(i)]['picUrl'] = item['al']['picUrl']
            img_url_dict[str(i)] = {}
            img_url_dict[str(i)]['url'] = item['al']['picUrl']
            # 歌手
            recommend_music[str(i)]['ar'] = ''
            for ar in item['ar']:
                recommend_music[str(i)]['ar'] += ar['name'] + ' '
            recommend_music[str(i)]['ar'] = recommend_music[str(i)]['ar'][:-1]
            # 时长
            recommend_music[str(i)]['dt'] = item['dt']
            # 名称
            recommend_music[str(i)]['name'] = item['name']
            # 是否为vip
            recommend_music[str(i)]['vip'] = True if item['fee'] == 1 else False
            i += 1

        # 批量爬取音乐图片
        imgs_path = self.async_function(self.get_pics(img_url_dict))
        for key in imgs_path.keys():
            recommend_music[key]['img_path'] = imgs_path[key]['save_path']
        result['data'] = recommend_music
        return result

    # 推荐音乐
    def old_recommend_music_info(self) -> dict:
        url = 'https://music.163.com/api/personalized/newsong'
        result = self.async_function(self.get_url(url=url))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']

        # 重新构建字典，筛选所需数据
        recommend_music = {}
        # 批量音乐图片url字典
        img_url_dict = {}
        i = 1
        for item in data['result']:
            # music_id
            recommend_music[i] = {}
            recommend_music[i]['id'] = item['id']
            # 图片地址
            recommend_music[i]['picUrl'] = item['picUrl']
            img_url_dict[i] = {}
            img_url_dict[i]['url'] = item['picUrl']
            # 歌手
            recommend_music[i]['ar'] = ''
            for ar in item['song']['artists']:
                recommend_music[i]['ar'] += ar['name'] + ' '
            recommend_music[i]['ar'] = recommend_music[i]['ar'][:-1]
            # 时长
            recommend_music[i]['dt'] = item['song']['duration']
            # 名称
            recommend_music[i]['name'] = item['song']['name']
            i += 1

        # 批量爬取音乐图片
        imgs_path = self.async_function(self.get_pics(img_url_dict))
        for key in imgs_path.keys():
            recommend_music[key]['img_path'] = imgs_path[key]['save_path']
        result['data'] = recommend_music

        return result

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 推荐音乐相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 单首音乐相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    def song_detail(self, song_id: str) -> dict:
        # 单首音乐信息
        url = 'https://music.163.com/api/song/detail'
        # 查询参数
        data = {
            "id": f"{song_id}",
            "ids": f"[{song_id}]",
            "limit": 10000,
            "offset": 0
        }
        print('爬取音乐基础数据1')
        result = self.async_function(self.post_url(url=url, data=data))
        print('爬取音乐基础数据2')

        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        # 筛选数据
        data = data['songs'][0]
        song_detail = {}
        song_detail['id'] = data['id']
        # 是否为vip
        song_detail['vip'] = True if data['fee'] == 1 else False
        # 图片地址
        song_detail['picUrl'] = data['album']['picUrl']
        if data['album']['picUrl']:
            song_detail['img_path'] = self.async_function(self.get_pic('0', data['album']['picUrl']))[1]
        else:
            song_detail['img_path'] = None
        # 歌手
        song_detail['ar'] = ''
        for ar in data['artists']:
            song_detail['ar'] += ar['name'] + ' '
        song_detail['ar'] = song_detail['ar'][:-1]
        # 时长
        song_detail['dt'] = data['duration']
        # 名称
        song_detail['name'] = data['name']
        # 歌词
        lrc = self.song_lyric(song_id)
        song_detail['lyric'] = lrc['data']
        # 比特率
        song_detail['br'] = self.find_all_values(data, 'bitrate')
        song_detail['max_br'] = max(self.find_all_values(data, 'bitrate'))
        result['data'] = song_detail

        return result

    def songs_detail(self, music_id_list: list[str], index: int = 1) -> dict:
        url = 'https://music.163.com/api/song/detail'
        # 查询参数
        data = {
            "ids": f'{music_id_list}'
        }
        result = self.async_function(self.post_url(url=url, data=data))

        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        # 接口返回成功
        data = data['songs']
        songs_detail = {}
        img_url_dict = {}
        i = index
        for item in data:
            # music_id
            music_id = str(item['id'])
            songs_detail[str(i)] = {}
            songs_detail[str(i)]['id'] = music_id
            # 是否为vip
            songs_detail[str(i)]['vip'] = True if item['fee'] == 1 else False
            # 图片地址
            songs_detail[str(i)]['picUrl'] = item['album']['picUrl']
            img_url_dict[str(i)] = {}
            img_url_dict[str(i)]['url'] = item['album']['picUrl']
            # 歌手
            songs_detail[str(i)]['ar'] = ''
            for ar in item['artists']:
                songs_detail[str(i)]['ar'] += ar['name'] + ' '
            songs_detail[str(i)]['ar'] = songs_detail[str(i)]['ar'][:-1]
            # 时长
            songs_detail[str(i)]['dt'] = item['duration']
            # 名称
            songs_detail[str(i)]['name'] = item['name']
            # 比特率
            songs_detail[str(i)]['br'] = self.find_all_values(item, 'bitrate')
            songs_detail[str(i)]['max_br'] = max(self.find_all_values(item, 'bitrate'))
            i += 1

        imgs_path = self.async_function(self.get_pics(img_url_dict))
        for key in imgs_path.keys():
            songs_detail[key]['img_path'] = imgs_path[key]['save_path']
        result['data'] = songs_detail

        return result

    def song_lyric(self, song_id) -> dict:
        # 获取单曲歌词
        url = f'http://music.163.com/api/song/lyric?os=osx&id={song_id}&lv=-1&kv=-1&tv=-1'
        result = self.async_function(self.get_url(url=url))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        result['data'] = {}

        try:
            result['data']['txt'] = data['lrc']['lyric']
            lrc_dict = {}
            for lrc in data['lrc']['lyric'].split('\n'):
                if lrc != '' and lrc != None:
                    # 将[00:000]此类的时间转换为毫秒值
                    time = lrc.split(']')[0][1:]
                    m = time.split(':')[0]  # 分钟
                    s = time.split(':')[1]  # 秒
                    time = int(int(m) * 60000 + float(s) * 1000)  # 组合为毫秒值
                    # 拆分单行歌词的词部分
                    lyric = lrc.split(']')[1] if len(lrc.split(']')) > 1 else ''  # 拆离单行歌词
                    # 添加到data
                    lrc_dict[time] = lyric
            result['data']['lyrics'] = lrc_dict
        except Exception as e:
            result['data']['txt'] = '[00:000] 暂无适配歌词'
            result['data']['lyrics'] = {0: '暂无适配歌词'}

        return result

    def save_song_mp3(self, song_id: str, level: str = 'standard', encode_type: str = 'acc') -> dict:
        # 下载单曲（接口高音质）
        # 音乐下载地址，level代表音质等级，encodeType代表编码类型，flac可存储无损音质，目前无法下载无损音乐
        # 音质 standard标准 higher较高 exhigh极高 lossless无损 hires
        # 编码类型 aac flac
        result = {}
        # 获取音乐信息
        detail = self.song_detail(song_id)
        result['song_detail'] = detail['data']

        music_name = result['song_detail']['name']

        # 生成歌词存放目录
        self.generate_dir(self.CacheDir)
        #
        # # 保存歌词
        # lrc_path = self.CacheDir + f'{song_id}.lrc'
        # lrc = result['song_detail']['lyric']['txt']
        # if lrc is not None:
        #     with open(lrc_path, 'w', encoding='utf-8') as f:
        #         f.write(lrc)
        # result['lrc_save_path'] = lrc_path

        # 通过接口获取高品质音乐下载地址
        # url = f'https://music.163.com/api/song/enhance/player/url/v1?ids=[{song_id}]&level=exhigh&encodeType=acc'
        url = f'https://music.163.com/api/song/enhance/player/url/v1?ids=[{song_id}]&level={level}&encodeType={encode_type}'
        data = {
            'ids': f'[{song_id}]',
            'level': 'exhigh',
            'encodeType': 'acc',
        }
        download_url = self.async_function(self.post_url(url=url, data=data))['original_data']
        print(download_url)
        music_path = None
        if download_url['code'] == 200:
            # 接口获取成功
            # 音乐类型
            music_type = download_url['data'][0]['type']
            # 下载地址
            url = download_url['data'][0]['url']
            music_path = self.CacheDir + f'{song_id}.{music_type}'
            # 流式下载
            music_path = self.async_function(self.async_download_large_file(url=url, save_path=music_path))
            # 音乐时长
            result['dt'] = download_url['data'][0]['time']
            # 音质
            result['level'] = download_url['data'][0]['level']
            # 比特率
            result['br'] = download_url['data'][0]['br']

        result['music_save_path'] = music_path

        result['lyric'] = {}
        result['lrc_index'] = 0

        return result

    def save_song_flac(self, song_id: str, level: str = 'hires', encode_type: str = 'flac') -> dict:
        # 下载单曲（接口高音质）
        # 音乐下载地址，level代表音质等级，encodeType代表编码类型，flac可存储无损音质，目前无法下载无损音乐
        # 音质 standard标准 higher较高 exhigh极高 lossless无损 hires
        # 编码类型 aac flac

        print('进入音乐下载')
        result = {}
        # 获取音乐信息
        detail = self.song_detail(song_id)
        print('爬取音乐基础数据')
        result['song_detail'] = detail['data']

        music_name = result['song_detail']['name']
        char_list = ['/', '\\', ':', '*', '?', '"', '<', '>', '|']
        for char in char_list:
            music_name.replace(char, '-')

        # 生成音乐存放目录
        self.generate_dir(self.CacheDir)

        # 保存歌词
        lrc_path = self.MusicSaveDir + f'{music_name}.lrc'
        lrc = result['song_detail']['lyric']['txt']
        if lrc is not None:
            with open(lrc_path, 'w', encoding='utf-8') as f:
                f.write(lrc)
        result['lrc_save_path'] = lrc_path

        # 通过接口获取高品质音乐下载地址
        # url = f'https://music.163.com/api/song/enhance/player/url/v1?ids=[{song_id}]&level=exhigh&encodeType=acc'
        url = f'https://music.163.com/api/song/enhance/player/url/v1?ids=[{song_id}]&level={level}&encodeType={encode_type}'
        data = {
            'ids': f'[{song_id}]',
            'level': 'exhigh',
            'encodeType': 'acc',
        }
        download_url = self.async_function(self.post_url(url=url, data=data))['original_data']
        print(download_url)
        music_path = None
        if download_url['code'] == 200:
            # 接口获取成功
            # 音乐类型
            music_type = download_url['data'][0]['type']
            # 下载地址
            url = download_url['data'][0]['url']
            music_path = self.MusicSaveDir + f'{music_name}.{music_type}'
            # 流式下载
            music_path = self.async_function(self.async_download_large_file(url=url, save_path=music_path))
            # 音乐时长
            result['dt'] = download_url['data'][0]['time']
            # 音质
            result['level'] = download_url['data'][0]['level']
            # 比特率
            result['br'] = download_url['data'][0]['br']

        result['music_save_path'] = music_path

        result['lyric'] = {}
        result['lrc_index'] = 0

        return result

    def save_song_v3(self, song_id) -> dict:
        # 下载单曲（接口）
        # 音乐下载地址，level代表音质等级，encodeType代表编码类型，flac可存储无损音质，目前无法下载无损音乐
        # 音质 standard标准 higher较高 exhigh极高 lossless无损 hires
        # 编码类型 aac flac
        result = {}
        # 获取音乐信息
        detail = self.song_detail(song_id)

        result['song_detail'] = detail['data']

        music_name = result['song_detail']['name']

        # 生成音乐存放目录
        self.generate_dir(self.MusicDir)

        # 保存歌词
        lrc_path = self.MusicDir + f'/{music_name}.lrc'
        lrc = result['song_detail']['lyric']
        if lrc is not None:
            with open(lrc_path, 'w', encoding='utf-8') as f:
                f.write(lrc)
        result['lrc_save_path'] = lrc_path

        music_path = None
        try:
            # 通过接口获取音乐下载url
            br = detail['data']['max_br']
            url = f'https://music.163.com/api/song/enhance/player/url?ids=["{song_id}"]&br={br}'
            download_info = json.loads(self.async_function(self.get_url(url=url))['data'].text)
            music_type = download_info['data'][0]['type']
            download_url = download_info['data'][0]['url']
        except Exception as e:
            print(e)

        # result['music_save_path'] = music_path

        return result

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 单首音乐相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 推荐歌单相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    def recommend_playlist(self, count: int = 25, page: int = 1, cat: str = '全部'):
        cats = {
            '全部': 'all',
            '流行': 'popular',
            '民谣': 'ballad',
            '轻音乐': 'light',
            '学习': 'learn',
            '运动': 'sport',
            '驾车': 'driving'
        }
        if page > 4:
            page = 4
        limit = count
        offset = (page - 1) * limit

        url = f'https://music.163.com/api/playlist/list?&limit={limit}&offset={offset}&cat={cat}&order=hot'
        result = self.async_function(self.get_url(url=url))

        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        # pprint(data)
        # 筛选数据
        # 歌单数量
        total_count = data['total']
        data = data['playlists']
        playlist_detail = {}
        # 当前页数
        playlist_detail['page'] = page
        # 实际最大页数
        playlist_detail['real_max_page'] = math.ceil(total_count / limit)
        # 设置最大页数为4，只加载前100条歌单
        playlist_detail['max_page'] = 4 if math.ceil(total_count / limit) > 4 else math.ceil(total_count / limit)
        # 歌单风格
        playlist_detail['cat'] = cat
        # 歌单信息
        playlist_detail['playlist'] = {}
        img_url_dict = {}
        i = (page - 1) * count + 1
        for item in data:
            playlist_detail['playlist'][str(i)] = {}
            # 歌单图片
            playlist_detail['playlist'][str(i)]['picUrl'] = item['coverImgUrl']
            img_url_dict[str(i)] = {}
            img_url_dict[str(i)]['url'] = item['coverImgUrl']
            # 歌单名称
            playlist_detail['playlist'][str(i)]['name'] = item['name']
            # 歌单id
            playlist_detail['playlist'][str(i)]['id'] = item['id']
            # 播放量
            playlist_detail['playlist'][str(i)]['playcount'] = item['playCount']
            i += 1
        imgs_path = self.async_function(self.get_pics(img_url_dict))
        for key in imgs_path.keys():
            playlist_detail['playlist'][key]['img_path'] = imgs_path[key]['save_path']
        result['data'] = playlist_detail

        return result

    def playlist_songs_info(self, playlist_id, count: int = 25, page: int = 1):
        url = f'https://music.163.com/api/v1/playlist/detail?id={playlist_id}'
        result = self.async_function(self.get_url(url=url))

        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        # pprint(data)
        # 筛选数据
        # 歌单数量
        data = data['playlist']
        total_count = len(data['trackIds'])
        playlist_songs = {}
        playlist_songs['songs_count'] = total_count
        # 当前页数
        playlist_songs['page'] = page
        # 最大页数
        playlist_songs['max_page'] = math.ceil(total_count / count)
        # id
        playlist_songs['id'] = data['id']
        # 歌单名称
        playlist_songs['name'] = data['name']
        # 播放量
        playlist_songs['playCount'] = data['playCount']
        # 歌单标签
        playlist_songs['tags'] = data['tags']
        # 图片url
        playlist_songs['img_url'] = data['coverImgUrl']
        playlist_songs['img_path'] = self.async_function(self.get_pic('0', data['coverImgUrl']))[1]

        # 本次要加载的音乐内容
        song_ids = []
        playlist_songs['trackIds'] = {}

        i = 0
        for item in data['trackIds']:
            if i >= count * (page - 1) and i < count * page:
                song_ids.append(item['id'])
            playlist_songs['trackIds'][str(i)] = item['id']
            i += 1

        # 歌单信息
        index = count * (page - 1) + 1
        songs_detail = self.songs_detail(song_ids, index)
        playlist_songs['songs'] = songs_detail['data']

        result['data'] = {
            'playlist_id': playlist_id,
            playlist_id: playlist_songs
        }

        return result

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 推荐歌单相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 搜索相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    # 单曲搜索
    def search(self, keywords: str, count: int = 25, page: int = 1) -> dict:
        # type搜索单曲(1)，歌手(100)，专辑(10)，歌单(1000)，用户(1002) *(type)*
        type = 1
        limit = count
        offset = (page - 1) * count
        url = f'https://music.163.com/api/search/get/web?csrf_token=hlpretag=&hlposttag=&s={keywords}&type={type}&offset={offset}&total=true&limit={limit}'
        result = self.async_function(self.get_url(url=url))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        # 接口返回成功
        data = data['result']
        # 筛选所需数据
        music_info = {
            'count': count,
            'keywords': keywords,
            'page': page,
            'max_page': math.ceil(data['songCount'] / count),
            'total': data['songCount'],
            'songs_detail': {},
        }
        # 获取音乐详细信息
        music_list = []
        for item in data['songs']:
            music_list.append(str(item['id']))
        music_info['songs_detail'] = self.songs_detail(music_list, index=offset + 1)['data']

        result['data'] = {
            'keywords': keywords,
            keywords: music_info,
        }
        return result

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 搜索相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 云盘相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    def cloud_info(self, page: int = 1, count: int = 30) -> dict:
        # 用户云盘内容（音乐直接根据id下载）
        limit = count
        offset = (page - 1) * count

        url = f'https://music.163.com/api/v1/cloud/get?limit={limit}&offset={offset}'
        result = self.async_function(self.get_url(url=url))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        # 接口返回成功
        # 筛选所需数据
        cloud_info = {}
        img_url_dict = {}
        # 云盘音乐总数
        cloud_info['count'] = data['count']
        # 云盘音乐页数
        cloud_info['page'] = page
        # 云盘音乐最大页数
        cloud_info['max_page'] = math.ceil(data['count'] / count)

        #
        cloud_info['songs'] = {}
        data = data['data']

        i = 1 + (page - 1) * count
        for item in data:
            cloud_info['songs'][i] = {}
            # 文件名称
            cloud_info['songs'][i]['songName'] = item['songName']
            # 专辑图片
            cloud_info['songs'][i]['picUrl'] = item['simpleSong']['al']['picUrl']
            img_url_dict[i] = {}
            img_url_dict[i]['url'] = item['simpleSong']['al']['picUrl']
            # 歌手
            cloud_info['songs'][i]['artist'] = item['artist']
            # 时长
            cloud_info['songs'][i]['dt'] = item['simpleSong']['dt']
            # 音乐名称
            cloud_info['songs'][i]['name'] = item['simpleSong']['name']
            # id
            cloud_info['songs'][i]['songId'] = item['songId']
            i += 1

        imgs_dict = self.async_function(self.get_pics(urls_dict=img_url_dict))
        for key in imgs_dict:
            cloud_info['songs'][key]['img_path'] = imgs_dict[key]['save_path']

        result['data'] = cloud_info
        return result

    def music_upload_info(self, file_path: str) -> dict:
        # 上传前准备，获取音乐信息
        """获取音频文件的元数据信息"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")

        ext = os.path.splitext(file_path)[1].lower()
        metadata = {
            'status': False,
            'name': file_path.split('/')[-1].split('.')[0],
            'filename': file_path.split('/')[-1],
            'ext': file_path.split('/')[-1].split('.')[-1],
            'duration_ms': 0,
            'bitrate': 0,
            'album': '',
            'artist': '',
            'md5': self.get_file_md5(file_path)
        }

        try:
            # 处理FLAC文件
            if ext == '.flac':
                audio = FLAC(file_path)
                # 计算时长（毫秒）
                metadata['duration_ms'] = int(audio.info.length * 1000)
                # 获取比特率（kbps）
                metadata['bitrate'] = audio.info.bitrate // 1000
                # 获取专辑信息
                metadata['album'] = audio.get('album', [''])[0]
                # 获取歌手信息
                metadata['artist'] = audio.get('artist', [''])[0]
                metadata['status'] = True
            # 处理MP3文件
            elif ext == '.mp3':
                audio = MP3(file_path)
                # 计算时长（毫秒）
                metadata['duration_ms'] = int(audio.info.length * 1000)
                # 获取比特率（kbps）
                metadata['bitrate'] = audio.info.bitrate // 1000

                # 尝试使用EasyID3获取标签
                try:
                    easy_audio = EasyID3(file_path)
                    metadata['album'] = easy_audio.get('album', [''])[0]
                    metadata['artist'] = easy_audio.get('artist', [''])[0]
                # 回退到原始ID3标签
                except:
                    id3_audio = ID3(file_path)
                    metadata['album'] = id3_audio.get('TALB', [None])[0] or ''
                    metadata['artist'] = id3_audio.get('TPE1', [None])[0] or ''
                metadata['status'] = True

            else:
                raise ValueError("不支持的格式，仅支持FLAC/MP3文件")

        except Exception as e:
            raise RuntimeError(f"解析失败: {str(e)}")

        return metadata

    def cloud_upload_check(self, music_info: dict) -> dict:
        # 检测是否需要上传文件
        url = 'https://interface.music.163.com/api/cloud/upload/check'
        data = {
            'bitrate': music_info['bitrate'],
            'ext': music_info['ext'],
            'length': music_info['duration_ms'],
            'md5': music_info['md5'],
            'songId': '0',
            'version': '1',
        }
        result = self.async_function(self.post_url(url=url, data=data))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        result['data'] = data
        return result

    def cloud_upload_token(self, music_info: dict) -> dict:
        # 获取上传token
        url = 'https://music.163.com/api/nos/token/alloc'
        data = {
            # 'bucket': '',
            'bucket': '',
            # 'bucket': 'jd-musicrep-privatecloud-audio-public',
            'ext': music_info['ext'],
            'filename': music_info['filename'],
            'filesize': music_info['duration_ms'],
            'local': 'false',
            'nos_product': '3',
            'type': 'audio',
            'md5': music_info['md5'],
        }
        result = self.async_function(self.post_url(url=url, data=data))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        result['data'] = data
        return result

    def cloud_upload_music(self, music_info: dict) -> dict:
        # 上传
        url = 'https://music.163.com/api/upload/cloud/info/v2'
        data = {
            'md5': music_info['md5'],
            'songid': music_info['songId'],
            'filename': music_info['filename'],  # 文件名
            'song': music_info['name'],  # 音乐名
            'album': music_info['album'] if music_info['album'] != '' else '未知专辑',
            'artist': music_info['artist'] if music_info['artist'] != '' else '未知艺术家',
            'bitrate': str(music_info['bitrate']),
            'resourceId': music_info['resourceId'],
        }
        result = self.async_function(self.post_url(url=url, data=data))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        result['data'] = data
        return result

    def cloud_upload_pub(self, music_info: dict) -> dict:
        # 提交上传状态
        url = 'https://interface.music.163.com/api/cloud/pub/v2'
        data = {
            'songid': str(music_info['songId_2'])
        }
        result = self.async_function(self.post_url(url=url, data=data))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        result['data'] = data
        return result

    def cloud_upload(self, file_path: str) -> dict:
        # 上传音乐到云盘
        # 上传状态
        upload_status = {
            'status': False,
            'msg': ''
        }

        music_info = self.music_upload_info(file_path)
        if not music_info['status']:
            upload_status['msg'] = '音乐文件解析失败'
            return upload_status

        pprint(music_info)

        # # 检测是否需要上传文件
        # result = self.cloud_upload_check(music_info)
        # # pprint(result)
        # if result['status'] != self.StatusSuccess:
        #     upload_status['msg'] = '音乐上传检查失败'
        #     return upload_status
        # # 获取songId后续上传使用
        # song_id = result['original_data']['songId']
        # music_info['songId'] = song_id

        # 获取上传token
        result = self.cloud_upload_token(music_info)
        # pprint(result)
        if result['status'] != self.StatusSuccess:
            upload_status['msg'] = '获取音乐上传token失败'
            return upload_status
        # 获取resourceId， 后续上传使用
        resourceId = result['data']['result']['resourceId']
        music_info['resourceId'] = resourceId

        # 检测是否需要上传文件
        result = self.cloud_upload_check(music_info)
        # pprint(result)
        if result['status'] != self.StatusSuccess:
            upload_status['msg'] = '音乐上传检查失败'
            return upload_status
        # 获取songId后续上传使用
        song_id = result['original_data']['songId']
        music_info['songId'] = song_id

        # 上传
        result = self.cloud_upload_music(music_info)
        # pprint(result)
        if result['status'] != self.StatusSuccess:
            upload_status['msg'] = '音乐上传云盘失败'
            return upload_status
        # 获取id供上传使用
        music_info['songId_2'] = result['data']['songId']

        # 最后一步上传
        result = self.cloud_upload_pub(music_info)
        # pprint(result)
        if result['status'] != self.StatusSuccess:
            upload_status['msg'] = '云盘最后上传失败'
            return upload_status

        upload_status['status'] = True
        upload_status['msg'] = '上传云盘成功'
        upload_status['data'] = result['data']

        return upload_status

    def get_file_md5(self, file_path):
        """计算文件的 MD5 哈希值"""
        with open(file_path, 'rb') as f:
            file_data = f.read()
            return hashlib.md5(file_data).hexdigest()

    def cloud_del(self, song_id: str) -> dict:
        # 删除云盘音乐
        url = f'https://music.163.com//api/cloud/del?songIds=[{song_id}]'
        result = self.async_function(self.get_url(url=url))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        result['data'] = data
        return result

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 云盘相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 用户信息相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    def self_user_info(self):
        # 本用户信息获取
        '''{
                     "code": 200,
                     "account": {
                         "id": 495748490,
                         "userName": "1_********408",
                         "type": 1,
                         "status": 0,
                         "whitelistAuthority": 0,
                         "createTime": 1496149374850,
                         "tokenVersion": 0,
                         "ban": 0,
                         "baoyueVersion": -2,
                         "donateVersion": 0,
                         "vipType": 0,
                         "anonimousUser": false,
                         "paidFee": true
                     },
                     "profile": {
                         "userId": 495748490,
                         "userType": 0,
                         "nickname": "张浩扬博士",
                         "avatarImgId": 109951166585520850,
                         "avatarUrl": "http://p1.music.126.net/P00FzVFxvt61-MpkUqjrUg==/109951166585520846.jpg",
                         "backgroundImgId": 109951166963928980,
                         "backgroundUrl": "http://p1.music.126.net/uoL57PaJvCLBH5joEwdVtw==/109951166963928975.jpg",
                         "signature": "灯红酒绿迷人醉",
                         "createTime": 1496149604332,
                         "userName": "1_********408",
                         "accountType": 1,
                         "shortUserName": "********408",
                         "birthday": 925747200000,
                         "authority": 0,
                         "gender": 1,
                         "accountStatus": 0,
                         "province": 130000,
                         "city": 130800,
                         "authStatus": 0,
                         "description": null,
                         "detailDescription": null,
                         "defaultAvatar": false,
                         "expertTags": null,
                         "experts": null,
                         "djStatus": 0,
                         "locationStatus": 30,
                         "vipType": 0,
                         "followed": false,
                         "mutual": false,
                         "authenticated": false,
                         "lastLoginTime": 1732978173332,
                         "lastLoginIP": "2408:822a:15a4:e3c0:d1af:7a71:3a95:9fda",
                         "remarkName": null,
                         "viptypeVersion": 1639154199052,
                         "authenticationTypes": 0,
                         "avatarDetail": null,
                         "anchor": false
                     }
                 }'''
        url = 'https://music.163.com/api/w/nuser/account/get'

        result = self.async_function(self.get_url(url=url))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        data = data['profile']
        if data == None:
            # 登录失效，返回None
            result['data'] = data
            return result

        user_info = {}
        # 用户名
        user_info['nickname'] = data['nickname']
        # 图片
        user_info['avatarUrl'] = data['avatarUrl']
        user_info['img_path'] = self.async_function(self.get_pic('0', data['avatarUrl']))[1]
        # 个性签名
        user_info['signature'] = data['signature']
        # id
        user_info['userId'] = data['userId']
        # vip
        user_info['vipType'] = data['vipType']
        result['data'] = user_info
        return result

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 用户信息相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 手机验证码登录相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    def get_phone_captcha(self, phone_number: str):
        # 获取登录验证码
        url = 'https://music.163.com/api/sms/captcha/sent'
        data = {
            'cellphone': phone_number,
            'ctcode': 86}

        result = self.async_function(self.post_url(url=url, data=data))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        result['data'] = data

        return result

    def login_phone_captcha(self, phone_number: str, captcha: str):
        # 获取登录验证码
        url = 'https://music.163.com/api/w/login/cellphone'
        data = {
            'phone': phone_number,
            'countrycode': '86',
            'rememberLogin': True,

            'password': '',
            'passwordHash': '',
            'captcha': captcha
        }

        result = self.async_function(self.post_url(url=url, data=data))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        if 'profile' in data:
            # 登录成功
            data = data['profile']
            user_info = {}
            # 用户名
            user_info['nickname'] = data['nickname']
            # 图片
            user_info['avatarUrl'] = data['avatarUrl']
            user_info['img_path'] = self.async_function(self.get_pic('0', data['avatarUrl']))[1]
            # 个性签名
            user_info['signature'] = data['signature']
            # id
            user_info['userId'] = data['userId']
            # vip
            user_info['vipType'] = data['vipType']
            result['data'] = user_info

            self.save_cookies()

        return result

    def need_login(self):
        # 登录状态检测，检测cookies是否过期
        '''{"code":200,"isNeedLogin":true}'''
        url = 'https://music.163.com/api/need/login/forplay'
        result = self.async_function(self.get_url(url=url))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        result['data'] = data
        return result

    def load_cookies(self):
        # 从本地文件加载cookies
        cookies_path = self.CookiesPath + 'netease_cloud_music.cookies'
        if os.path.exists(cookies_path):
            # cookies文件存在，导入session
            with open(cookies_path, 'rb') as f:
                cookies = pickle.load(f)
                self.AsyncClient.cookies.jar._cookies = cookies
            # 判断是否需要登录
            data = self.need_login()
            pprint(data)
            if data['data']:
                need_login = data['data']['isNeedLogin']
            else:
                need_login = False
            if need_login:
                print('cookies过期，需要重新登陆')
                return False
            else:
                print('登录状态载入成功，cookies有效')
                return self.self_user_info()
        else:
            print('不存在session文件，需要重新登陆')
            return False

    # 保存save_cookies
    def save_cookies(self):
        # 保存cookies
        self.generate_dir(self.CookiesPath)
        path = self.CookiesPath + 'netease_cloud_music.cookies'
        with open(path, 'wb') as f:
            pickle.dump(self.AsyncClient.cookies.jar._cookies, f)
        print('cookies已保存')
        return

    def logout(self):
        # 登出
        # 登出
        url = 'https://music.163.com/api/logout'
        result = self.async_function(self.get_url(url=url))
        if result['status'] != self.StatusSuccess:
            # 抓取失败则直接返回
            return result
        data = result['original_data']
        result['data'] = data
        return result

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 手机验证码登录相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓ 手机验证码登录相关方法 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓'''

    def check_dns(self):
        """测试DNS解析能力"""
        try:
            start = time.time()
            socket.gethostbyname('www.baidu.com')
            return round((time.time() - start) * 1000, 2)  # 返回延迟(毫秒)
        except socket.error:
            return False  # 失败返回False

    def check_tcp(self):
        """测试TCP连接能力"""
        targets = [('www.baidu.com', 80), ('www.qq.com', 80)]
        for host, port in targets:
            try:
                sock = socket.create_connection((host, port), self.test_timeout)
                sock.close()
                return True  # 任意一个成功即返回True
            except (socket.timeout, socket.error):
                continue
        return False

    def check_http(self):
        """测试HTTP请求能力"""
        targets = ['http://www.baidu.com', 'http://www.163.com']
        for url in targets:
            try:
                start = time.time()
                response = requests.get(url, headers=self.test_headers, timeout=self.test_timeout)
                if response.status_code == 200:
                    return round((time.time() - start) * 1000, 2)  # 返回延迟
            except requests.exceptions.RequestException:
                continue
        return False

    def check_https(self):
        """测试HTTPS请求能力"""
        targets = ['https://www.baidu.com', 'https://www.qq.com']
        for url in targets:
            try:
                start = time.time()
                response = requests.get(url, headers=self.test_headers, timeout=self.test_timeout)
                if response.status_code == 200:
                    return round((time.time() - start) * 1000, 2)  # 返回延迟
            except requests.exceptions.RequestException:
                continue
        return False

    def network_test(self):
        """执行所有诊断测试并返回简明结果"""
        results = {
            'DNS': self.check_dns(),
            'TCP': self.check_tcp(),
            'HTTP': self.check_http(),
            'HTTPS': self.check_https()
        }

        # 生成状态报告
        report = []
        for test, result in results.items():
            if result is False:
                report.append(f"{test}: ✗ 失败")
            elif test == 'DNS':
                report.append(f"{test}: ✓ 正常 (延迟: {result}ms)")
            elif test == 'TCP':
                report.append(f"{test}: ✓ 正常")
            else:
                report.append(f"{test}: ✓ 正常 (延迟: {result}ms)")

        # return "\n".join(report)
        return results

    '''↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑ 手机验证码登录相关方法 ↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑↑'''

    '''工具方法'''

    def set_cookies(self, cookies: str):
        # 请求头中设置cookies
        self.headers['cookie'] = cookies
        return

    def set_cache_path(self, cache_path: str):
        # 设置缓存路径
        self.CacheDir = cache_path
        return

    def set_save_path(self, save_path: str):
        # 设置保存路径
        self.MusicDir = save_path
        return

    # 生成随机UA
    def random_ua(self):
        return UserAgent().random

    # 生成目录
    def generate_dir(self, dir_name: str):
        if not os.path.exists(dir_name):
            os.mkdir(dir_name)
        return

    def find_all_values(self, data, target_key):
        """
        递归遍历字典和列表，收集所有目标键对应的值。

        :param data: 要遍历的数据（字典、列表等）
        :param target_key: 目标键名
        :return: 所有匹配的值的列表
        """
        results = []

        # 如果是字典，遍历键值对
        if isinstance(data, dict):
            for key, value in data.items():
                # 如果当前键匹配目标键，收集值
                if key == target_key:
                    results.append(value)
                # 递归遍历值（可能是嵌套结构）
                results.extend(self.find_all_values(value, target_key))

        # 如果是列表或元组，遍历元素
        elif isinstance(data, (list, tuple)):
            for item in data:
                results.extend(self.find_all_values(item, target_key))

        # 其他类型（如字符串、数字）不处理
        return results

    def trans_time(self, time):
        # 将毫秒转换为分秒
        total_seconds = int(time) // 1000
        minutes = total_seconds // 60
        seconds = total_seconds % 60

        # 使用 zfill 补零
        return f"{str(minutes).zfill(2)}:{str(seconds).zfill(2)}"

    # 基础设置
    Timeout = 15  # 超时时间
    CacheDir = './music/'  # 音频保存路径
    MusicSaveDir = './music/'  # 音频保存路径
    PicDir = './pic/'  # 图片保存路径
    CookiesPath = './cookies/'
    ChunkSize = 1024 * 1024 * 2  # 分块单次下载大小
    # ChunkSize = 1024 * 256  # 分块单次下载大小

    # 爬虫状态
    StatusGetError = 0  # 爬取失败
    StatusApiError = 1  # 爬取成功但接口返回失败
    StatusSuccess = 2  # 接口返回成功


if __name__ == '__main__':
    'http://music.163.com/song/media/outer/url?id=ID数字.mp3'
    n = NeteaseCloudMusicAPI_V3()
    t1 = time.time()

    # pprint(n.save_song_mp3('2656126620'))
    # pprint(n.song_detail('2656126620'))
    pprint(n.network_test())
    print(time.time() - t1)
