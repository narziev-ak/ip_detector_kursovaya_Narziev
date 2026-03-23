import requests


class IpInfoClient:
    def __init__(self):
        self.base_url = 'https://ipinfo.io'

    def get_ip_info(self, ip):
        try:
            response = requests.get(f'{self.base_url}/{ip}/geo', timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            return None
