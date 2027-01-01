import requests
import json

import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="./.env")
channel_name = 'shenyun'

API_KEY = os.getenv("API_KEY")
url = f'https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={channel_name}&key={API_KEY}'

response = requests.get(url)

print(response)

data = response.json()

print(json.dumps(data, indent = 4)  )

