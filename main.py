# Импорт встроенной библиотеки для работы веб-сервера
import json
import urllib
from http.server import BaseHTTPRequestHandler, HTTPServer
import time

# Для начала определим настройки запуска
hostName = "localhost"  # Адрес для доступа по сети
serverPort = 8080  # Порт для доступа по сети


class MyServer(BaseHTTPRequestHandler):
    """
            Специальный класс, который отвечает за
            обработку входящих запросов от клиентов
    """

    def do_GET(self):
        """ Метод для обработки входящих GET-запросов """
        self.send_response(200)  # Отправка кода ответа
        self.send_header("Content-type", "text/html")  # Отправка типа данных, который будет передаваться
        self.end_headers()  # Завершение формирования заголовков ответа
        with open('src/contacts.html', 'r', encoding='utf-8') as f:
            contacts = f.read()
        self.wfile.write(bytes(contacts, "utf-8"))  # Тело ответа

    def do_POST(self):
        """ Метод обработки входящих POST-запросов """
        # определяем длину тела запроса
        content_length = int(self.headers['Content-Length'])

        # Читаем данные из тела запроса
        post_data = self.rfile.read(content_length)

        # декодирование данных
        if 'application/x-www-form-urlencoded' in self.headers['Content-Type']:
            # Декодируем и разбираем параметры
            post_params = urllib.parse.parse_qs(post_data.decode('utf-8'))
            print("POST params:", post_params)

        # Вариант 2: если данные в формате JSON
        elif 'application/json' in self.headers['Content-Type']:
            try:
                json_data = json.loads(post_data.decode('utf-8'))
                print("JSON data:", json_data)
            except json.JSONDecodeError:
                self.send_error(400, "Invalid JSON")
                return
        else:
            # Неподдерживаемый тип данных
            self.send_error(415, "Unsupported Media Type")
            return

        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        response = json.dumps({"status": "success", "message": "Данные получены"})
        self.wfile.write(bytes(response, "utf-8"))


if __name__ == "__main__":
    # Инициализация веб-сервера, который будет по заданным параметрах в сети
    # принимать запросы и отправлять их на обработку специальному классу, который был описан выше
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        # Cтарт веб-сервера в бесконечном цикле прослушивания входящих запросов
        webServer.serve_forever()
    except KeyboardInterrupt:
        # Корректный способ остановить сервер в консоли через сочетание клавиш Ctrl + C
        pass

    # Корректная остановка веб-сервера, чтобы он освободил адрес и порт в сети, которые занимал
    webServer.server_close()
    print("Server stopped.")
