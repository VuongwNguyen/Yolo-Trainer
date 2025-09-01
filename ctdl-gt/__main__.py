import requests

def main():
    url ="https://be-moon.onrender.com/gallary/items"
    response = requests.get(url)
    data = response.json()
    if (response.status_code == 200):
        print(f"data: {data}")


main()