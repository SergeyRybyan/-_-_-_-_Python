import datetime
import requests


def get_employees():
    time = datetime.datetime.now().time()
    print(f"Текущее время: {time}")
