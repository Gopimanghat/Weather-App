import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget,
                             QLabel, QPushButton,
                             QVBoxLayout, QHBoxLayout,
                             QLineEdit)

from PyQt5.QtCore import Qt
from requests import HTTPError, RequestException


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter city name:", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get weather", self)
        self.temprature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")

        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temprature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)
        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temprature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temprature_label.setObjectName("temprature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
            QLabel , QPushButton{
            font-family:calibri;
            }
            QLabel#city_label{
                font-size: 40px;
                font-style: italic;


            }
            QPushButton#get_weather_button{
                font-size: 40px;
                font-weight:bold;
            }

            QLineEdit#city_input{
                font-size:30px;
                font-weight:bold;
            }
            QLabel#temprature_label{
                font-size:75px;
            }
            QLabel#emoji_label{
                font-size:60px;
            }
            QLabel#description_label{
                font-size:50px;
            }

            """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        api_key = "49600be2dc3fdc208cfb19fa8cfae28e"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:

            response = requests.get(url)
            response.raise_for_status()  # this is error module code/status
            data = response.json()

            if str(data["cod"]) == "200":
                self.display_weather(data)

        except requests.exceptions.HTTPError as httperror:
            match response.status_code:
                case 400:
                    self.display_error("bad request , please check your input")
                case 401:
                    self.display_error("invaid api key")
                case 403:
                    self.display_error("access is denied")
                case 404:
                    self.display_error("city not found")
                case 500:
                    self.display_error("internal server error")
                case 502:
                    self.display_error("bad gateway")
                case 503:
                    self.display_error("service un avaliable")
                case 504:
                    self.display_error("gateway turnout,no response from server")
                case _:
                    self.display_error(f"http error found {httperror}")
        except requests.exceptions.ConnectionError:
            self.display_error("connection error , check your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error : \n the request timed out")
        except requests.exceptions.TooManyRedirects:
            self.display_error(" too many redirects, check the url if it is proper or not")


        except requests.exceptions.RequestException as req_error:
            self.display_error(f" Request error : \n {req_error}")

    def display_error(self, messsage):
        self.temprature_label.setStyleSheet("font-size: 30px;")
        self.temprature_label.setText(messsage)
        self.emoji_label.clear()
        self.description_label.clear()

    def display_weather(self, data):
        temprature_k = data["main"]["temp"]
        temprature_c = temprature_k - 273.15
        print(temprature_c)
        self.temprature_label.setStyleSheet("font-size: 65px; font-weight:bold")
        self.temprature_label.setText(f"{temprature_c:.0f}°C")
        weather_id = data["weather"][0]["id"]
        print(data)
        weather_description = data["weather"][0]["description"]
        print(weather_description)
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setStyleSheet("font-size: 55px; font-weight:italic; font-family: Georgia")
        self.description_label.setText(f"{weather_description}")

    @staticmethod
    def get_weather_emoji(weather_id):
        if weather_id >= 200 and weather_id <= 232:
            return "⚡"
        elif 300 <= weather_id <= 321:
            return "☁️"
        elif 500 <= weather_id <= 531:
            return "☔⛈️"
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 700 <= weather_id <= 741:
            return "🍃"
        elif weather_id == 762:
            return "🆗"
        elif weather_id == 800:
            return "☀️"
        elif 800 <= weather_id <= 804:
            return "🌤️"
        else:
            return ""


if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())

