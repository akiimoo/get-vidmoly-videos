import requests
import random
import getUserAgent
from time import sleep
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor

alphabet = list(string.ascii_letters + string.digits)

config = {'user-agent': getUserAgent.getAgent()}
proxies = {'http': f'http://{getUserAgent.getProxy()}'}

def generateLink():
    randomCode = ''
    for i in range(0, 12):
        randomCode += alphabet[random.randint(0, len(alphabet) - 1)]
    url = f'https://vidmoly.net/embed-{randomCode}.html'
    return url

def isValidURL(url):
    try:
        req = requests.request(method="GET", url=url, headers=config, proxies=proxies, timeout=5)
        soup = BeautifulSoup(req.text, 'lxml')
        banner = soup.find('div')
        if banner.text == '':
            pass
        else:
            return True
    except Exception as e:
        print(e)
    return False

def vidmolyGetLinks():
    with open('vidmolyLinks.txt', 'w+') as file:
        while True:
            url = generateLink()
            if isValidURL(url):
                file.write(url)

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=100) as pool:

        pool.submit(vidmolyGetLinks)
