import requests

url = "https://github.com/Karthi162001/gcp-zero-to-hero.git"
response = requests.get(url)

if response.status_code == 200:
    with open("downloaded_file.py", "wb") as f:
        f.write(response.content)
    print("File downloaded successfully.")
else:
    print("Failed to download file:", response.status_code)
