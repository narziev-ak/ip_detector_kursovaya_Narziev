from ipify_client import IpifyClient
from ipinfo_client import IpInfoClient
from yandex_disk_client import YandexDiskClient
import json
import os


def main():
    token = input('Введите токен Яндекс.Диска: ')
    folder_name = 'ip_detector'
    file_name = 'ip_info.json'

    ipify_client = IpifyClient()
    ipinfo_client = IpInfoClient()
    yandex_disk_client = YandexDiskClient(token)

    ip = ipify_client.get_ip()
    if not ip:
        print('Не удалось получить IP-адрес')
        return

    ip_data = ipinfo_client.get_ip_info(ip)
    if not ip_data:
        print('Не удалось получить информацию по IP')
        return

    with open(file_name, 'w', encoding='utf-8') as file:
        json.dump(ip_data, file, ensure_ascii=False, indent=4)

    if yandex_disk_client.create_folder(folder_name):
        print('Папка на Яндекс.Диске готова')
    else:
        print('Не удалось создать папку на Яндекс.Диске')
        return

    remote_path = f'{folder_name}/{file_name}'

    if yandex_disk_client.upload_file(file_name, remote_path):
        print('Файл успешно загружен на Яндекс.Диск')
        os.remove(file_name)
    else:
        print('Не удалось загрузить файл на Яндекс.Диск')


if __name__ == '__main__':
    main()
