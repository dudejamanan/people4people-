from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

import os

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload"
]

# ----------------------
# Load metadata
# ----------------------

with open("title.txt", "r", encoding="utf-8") as f:
    title = f.read().strip()

with open("description.txt", "r", encoding="utf-8") as f:
    description = f.read().strip()

with open("hashtags.txt", "r", encoding="utf-8") as f:
    hashtags = f.read().strip()

# ----------------------
# Authentication
# ----------------------

creds = None

if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file(
        "token.json",
        SCOPES
    )

if not creds or not creds.valid:

    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())

    else:
        flow = InstalledAppFlow.from_client_secrets_file(
            "client_secret.json",
            SCOPES
        )

        creds = flow.run_local_server(port=0)

    with open("token.json", "w") as token:
        token.write(creds.to_json())

# ----------------------
# Build YouTube client
# ----------------------

youtube = build(
    "youtube",
    "v3",
    credentials=creds
)

# ----------------------
# Upload
# ----------------------

request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": title,
            "description": f"{description}\n\n{hashtags}",
            "categoryId": "22"
        },
        "status": {
            "privacyStatus": "public"
        }
    },
    media_body=MediaFileUpload(
        "output/short.mp4",
        resumable=True
    )
)

response = request.execute()

print("Uploaded Successfully!")
print("Video ID:", response["id"])