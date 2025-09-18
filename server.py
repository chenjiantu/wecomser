#!/usr/bin/env python3
"""
简单的HTTP服务器，用于本地预览网站
"""

import http.server
import socketserver
import os
import webbrowser
import sys

# 设置端口
PORT = 8000

# 获取当前目录
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    
    def end_headers(self):
        # 添加一些有用的响应头
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

def start_server():
    """启动服务器"""
    try:
        with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
            print(f"🚀 服务器已启动！")
            print(f"📁 服务目录: {DIRECTORY}")
            print(f"🌐 访问地址: http://localhost:{PORT}")
            print(f"📱 局域网访问: http://{{your-ip}}:{PORT}")
            print(f"\n按 Ctrl+C 停止服务器\n")
            
            # 自动打开浏览器
            if len(sys.argv) > 1 and sys.argv[1] == '--no-browser':
                print("跳过自动打开浏览器")
            else:
                webbrowser.open(f'http://localhost:{PORT}')
            
            # 启动服务器
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n\n👋 服务器已停止")
        sys.exit(0)
    except OSError as e:
        if e.errno == 48:  # 端口已被占用
            print(f"❌ 错误：端口 {PORT} 已被占用")
            print(f"💡 请尝试关闭占用该端口的程序，或修改 PORT 变量使用其他端口")
        else:
            print(f"❌ 错误：{e}")
        sys.exit(1)

if __name__ == '__main__':
    print("=" * 50)
    print("企业智能化转型咨询网站 - 本地预览服务器")
    print("=" * 50)
    start_server()
