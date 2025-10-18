import os
import base64
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from django.conf import settings

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def get_gmail_service():
    """Get authenticated Gmail API service"""
    creds = None
    
    # The file token.json stores the user's access and refresh tokens
    if os.path.exists(settings.GMAIL_TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(settings.GMAIL_TOKEN_FILE, SCOPES)
    
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                settings.GMAIL_CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save the credentials for the next run
        with open(settings.GMAIL_TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())
    
    return build('gmail', 'v1', credentials=creds)

def check_email_in_inbox(email_address, test_code):
    """
    Check if an email with test_code exists in the specified Gmail inbox
    Returns: dict with 'received' (bool) and 'folder' (str)
    """
    try:
        service = get_gmail_service()
        
        # Search for emails with test code in subject
        query = f'subject:{test_code}'
        results = service.users().messages().list(
            userId='me',
            q=query,
            maxResults=10
        ).execute()
        
        messages = results.get('messages', [])
        
        if not messages:
            return {'received': False, 'folder': 'not_received'}
        
        # Get the first matching message
        msg_id = messages[0]['id']
        message = service.users().messages().get(
            userId='me',
            id=msg_id,
            format='metadata'
        ).execute()
        
        # Check labels to determine folder
        labels = message.get('labelIds', [])
        
        if 'SPAM' in labels:
            folder = 'spam'
        elif 'CATEGORY_PROMOTIONS' in labels:
            folder = 'promotions'
        elif 'INBOX' in labels:
            folder = 'inbox'
        else:
            folder = 'inbox'  # Default
        
        return {
            'received': True,
            'folder': folder
        }
        
    except Exception as e:
        print(f"Error checking email: {str(e)}")
        return {'received': False, 'folder': 'not_received'}

def authenticate_gmail():
    """
    One-time authentication setup
    Run this as a management command
    """
    service = get_gmail_service()
    print("Gmail authentication successful!")
    return service