import socket
import requests
import time


class NetworkDiagnoser:
    def __init__(self, test_timeout=5):
        self.test_timeout = test_timeout
        self.test_headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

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
            except (socket.test_timeout, socket.error):
                continue
        return False

    def check_http(self):
        """测试HTTP请求能力"""
        targets = ['http://www.baidu.com', 'http://www.163.com']
        for url in targets:
            try:
                start = time.time()
                response = requests.get(url, test_headers=self.test_headers, test_timeout=self.test_timeout)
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
                response = requests.get(url, test_headers=self.test_headers, test_timeout=self.test_timeout)
                if response.status_code == 200:
                    return round((time.time() - start) * 1000, 2)  # 返回延迟
            except requests.exceptions.RequestException:
                continue
        return False

    def diagnose(self):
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

        return "\n".join(report)


# 使用示例
if __name__ == "__main__":
    diagnoser = NetworkDiagnoser(test_timeout=3)
    print("=" * 40)
    print("网络诊断结果:")
    print(diagnoser.diagnose())
    print("=" * 40)