from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import base64
import pandas as pd

# -----------------------
# AUTHENTICATION
# -----------------------
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

flow = InstalledAppFlow.from_client_secrets_file(
    'credential.json',
    SCOPES
)

creds = flow.run_local_server(port=0)
service = build('gmail', 'v1', credentials=creds)

# -----------------------
# FETCH EMAIL IDS
# -----------------------
results = service.users().messages().list(
    userId='me',
    maxResults=10
).execute()

messages = results.get('messages', [])
print("Fetched email IDs:", messages)

# -----------------------
# FUNCTION TO READ EMAIL
# -----------------------
def get_email_text(service, msg_id):
    msg = service.users().messages().get(
        userId='me',
        id=msg_id,
        format='full'
    ).execute()

    headers = msg['payload']['headers']
    subject = ""
    for h in headers:
        if h['name'] == 'Subject':
            subject = h['value']

    body = ""
    if 'parts' in msg['payload']:
        for part in msg['payload']['parts']:
            if part['mimeType'] == 'text/plain' and 'data' in part['body']:
                body = base64.urlsafe_b64decode(
                    part['body']['data']
                ).decode('utf-8', errors='ignore')
    else:
        if 'data' in msg['payload']['body']:
            body = base64.urlsafe_b64decode(
                msg['payload']['body']['data']
            ).decode('utf-8', errors='ignore')

    return subject, body

# -----------------------
# EXTRACT EMAIL CONTENT
# -----------------------
emails = []

for m in messages:
    subject, body = get_email_text(service, m['id'])
    emails.append({
        "subject": subject,
        "body": body
    })

df = pd.DataFrame(emails)
print(df.head())

# -----------------------
# SAVE DATASET
# -----------------------
df.to_csv("raw_emails.csv", index=False)
print("✅ raw_emails.csv created")
