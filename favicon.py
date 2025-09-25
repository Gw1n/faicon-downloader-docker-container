import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def download_favicon(url, save_path="favicon.ico"):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        icon_link = soup.find("link", rel="icon")
        if not icon_link:
            icon_link = soup.find("link", rel="shortcut icon")

        if icon_link:
            icon_url = icon_link.get("href")

            if not icon_url.startswith('http'):
                icon_url = urljoin(url, icon_url)

            icon_response = requests.get(icon_url, stream=True)
            icon_response.raise_for_status()

            with open(save_path, 'wb') as f:
                for chunk in icon_response.iter_content(1024):
                    f.write(chunk)
            print(f"Icon has been successfully downloaded and saved in {save_path}")
        else:
            print("Unable to find icon")

    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    link = input("Enter website URL: ")
    download_favicon(link, "./favicon.ico")
