import requests
from bs4 import BeautifulSoup
import io
from PIL import Image

DLPath = input("Enter download path: ")
url = input("Enter chapter URL: ")
seriesAbbr= input("Enter series abbreviation: ")

result = requests.get(url).text
doc = BeautifulSoup(result, "html.parser")

ReContents = doc.find_all(class_="renewal_contents")
counter = 0
ImgURL = ReContents[0].find_all("img")[counter]["src"]

def DownloadingImg(download_path, url, file_name):
    image_content = requests.get(url).content
    image_file = io.BytesIO(image_content)
    image = Image.open(image_file)
    file_path = download_path + file_name
    print("Path: " + file_path)
    with open(file_path, "wb") as f:
        image.save(f, "JPEG")

while counter < len(ReContents[0].find_all("img")):
    try:
        DownloadingImg(DLPath, ImgURL, seriesAbbr + "_" + str(counter) + ".jpg")
        print("Image #" + str(counter) + " successfully downloaded.")
        counter += 1
        ImgURL = ReContents[0].find_all("img")[counter]["src"]
    except IndexError:
        print("All images have been downloaded.")
        break