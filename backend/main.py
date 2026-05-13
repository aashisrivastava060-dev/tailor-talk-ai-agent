from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from google.oauth2 import service_account
from googleapiclient.discovery import build

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SCOPES = ["https://www.googleapis.com/auth/drive"]

creds = service_account.Credentials.from_service_account_file(
    "service_account.json",
    scopes=SCOPES
)

service = build("drive", "v3", credentials=creds)


@app.post("/search")
def search(data: dict):

    query = data.get("message", "")

    results = service.files().list(
        pageSize=20,
        fields="files(id,name,mimeType,webViewLink)"
    ).execute()

    files = results.get("files", [])

    matched_files = []

    for file in files:

        name = file.get("name", "").lower()

        if query.lower() in name:
            matched_files.append({
                "name": file["name"],
                "link": f"https://drive.google.com/file/d/{file['id']}/view"
            })

    return {"files": matched_files}