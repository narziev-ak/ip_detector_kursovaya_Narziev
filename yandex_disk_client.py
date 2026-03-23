import requests


class YandexDiskClient:
    def __init__(self, token):
        self.base_url = 'https://cloud-api.yandex.net/v1/disk/resources'
        self.headers = {'Authorization': f'OAuth {token}'}

    def create_folder(self, folder_name):
        try:
            response = requests.put(
                self.base_url,
                headers=self.headers,
                params={'path': folder_name},
                timeout=10
            )
            return response.status_code in [201, 409]
        except requests.RequestException:
            return False

    def get_upload_link(self, remote_path):
        try:
            response = requests.get(
                f'{self.base_url}/upload',
                headers=self.headers,
                params={'path': remote_path, 'overwrite': 'true'},
                timeout=10
            )
            response.raise_for_status()
            return response.json().get('href')
        except requests.RequestException:
            return None

    def upload_file(self, local_file, remote_path):
        upload_link = self.get_upload_link(remote_path)
        if not upload_link:
            return False

        try:
            with open(local_file, 'rb') as file:
                response = requests.put(upload_link, files={'file': file}, timeout=30)
            return response.status_code == 201
        except (requests.RequestException, OSError):
            return False
