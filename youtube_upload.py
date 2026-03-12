# Minimal YouTube uploader (Python)
# Requires:
# pip install google-auth-oauthlib google-api-python-client
#
# 1) Create OAuth client in Google Cloud Console (Desktop app).
# 2) Save client_secret.json next to this file.
# 3) First run will open a browser for consent and store token.json.
#
# Usage:
# python youtube_upload.py --file short.mp4 --title "My Short" --desc "..." --tags "tag1,tag2" --privacy public --made_for_kids False

import argparse, os, json, sys
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def get_service():
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("client_secret.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as token:
            token.write(creds.to_json())
    return build("youtube", "v3", credentials=creds)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--file", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--desc", default="")
    p.add_argument("--tags", default="")
    p.add_argument("--privacy", default="unlisted", choices=["public","private","unlisted"])
    p.add_argument("--made_for_kids", type=lambda x: x.lower()=="true", default=False)
    args = p.parse_args()

    service = get_service()
    body = dict(
        snippet=dict(title=args.title, description=args.desc, tags=[t.strip() for t in args.tags.split(",") if t.strip()]),
        status=dict(privacyStatus=args.privacy, selfDeclaredMadeForKids=args.made_for_kids),
    )
    media = MediaFileUpload(args.file, chunksize=-1, resumable=True, mimetype="video/*")
    req = service.videos().insert(part="snippet,status", body=body, media_body=media)
    resp = None
    while resp is None:
        status, resp = req.next_chunk()
        if status:
            print(f"Uploaded {int(status.progress()*100)}%")
    print("Video ID:", resp["id"])

if __name__ == "__main__":
    main()