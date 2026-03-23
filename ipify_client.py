import requests


class IpifyClient:
    def __init__(self):
        self.url = 'https://api.ipify.org/?format=json'

    def get_ip(self):
        try:
            response = requests.get(self.url, timeout=10)
            response.raise_for_status()
            data = response.json()
            return data.get('ip')
        except requests.RequestException:
            return None
