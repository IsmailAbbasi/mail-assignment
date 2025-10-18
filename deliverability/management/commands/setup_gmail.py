from django.core.management.base import BaseCommand
from deliverability.gmail_checker import authenticate_gmail

class Command(BaseCommand):
    help = 'Authenticate Gmail API (run once)'

    def handle(self, *args, **options):
        self.stdout.write('Setting up Gmail authentication...')
        try:
            authenticate_gmail()
            self.stdout.write(self.style.SUCCESS('Gmail authentication successful!'))
            self.stdout.write('You can now use the Gmail API to check emails.')
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error: {str(e)}'))