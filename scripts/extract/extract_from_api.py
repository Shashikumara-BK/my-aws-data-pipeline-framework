import requests

def extract_from_api(url, params=None):
    r = requests.get(url, params=params)
    r.raise_for_status()
    return r.json()

if __name__ == '__main__':
    print(extract_from_api('https://jsonplaceholder.typicode.com/posts/1'))
