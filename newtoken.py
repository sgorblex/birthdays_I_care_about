#!/usr/bin/env python3

import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

credentials_file = "credentials.json"
token_file = "token.json"

gapi_perms = ["https://www.googleapis.com/auth/calendar"]


def main():
    creds = None
    if os.path.exists(token_file):
        creds = Credentials.from_authorized_user_file(token_file, gapi_perms)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(credentials_file):
                print(
                    f"You need to put your Google API credentials in {credentials_file}")
                exit(1)
            flow = InstalledAppFlow.from_client_secrets_file(
                credentials_file, gapi_perms)
            creds = flow.run_local_server(port=0)
        with open(token_file, 'w') as token:
            token.write(creds.to_json())


if __name__ == "__main__":
    main()
