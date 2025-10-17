#!/usr/bin/env python3
"""
Простой HTTP сервер для тестирования Web App локально
"""

import http.server
import socketserver
import webbrowser
import os
from pathlib import Path

PORT = 8000

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Добавляем CORS заголовки
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

def main():
    web_dir = Path(__file__).parent
    os.chdir(web_dir)
    
    print("🌍 Weather Bot Web App - Локальный сервер")
    print("=" * 50)
    print(f"📁 Директория: {web_dir}")
    print(f"🔗 Главная страница: http://localhost:{PORT}/")
    print(f"🗺️ Web App: http://localhost:{PORT}/weather_map.html")
    print(f"🛑 Для остановки нажмите Ctrl+C")
    print("=" * 50)
    
    try:
        with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
            print(f"✅ Сервер запущен на порту {PORT}")
            
            # Автоматически открываем браузер
            try:
                webbrowser.open(f'http://localhost:{PORT}/')
                print("🌐 Браузер открыт автоматически")
            except:
                print("💡 Откройте браузер вручную")
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n👋 Сервер остановлен")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"❌ Порт {PORT} уже используется")
            print(f"💡 Попробуйте другой порт или остановите процесс")
        else:
            print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    main()