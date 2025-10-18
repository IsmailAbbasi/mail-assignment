from django.shortcuts import render
from django.http import JsonResponse
from .forms import SpamCheckForm
import requests

def index(request):
    if request.method == 'POST':
        form = SpamCheckForm(request.POST)
        if form.is_valid():
            email_content = form.cleaned_data['email_content']
            # Here you would implement the logic to check the email for spam
            # For demonstration, let's assume we send it to an external API
            response = requests.post('https://api.spamcheck.com/check', data={'email_content': email_content})
            result = response.json()
            return JsonResponse(result)
    else:
        form = SpamCheckForm()
    return render(request, 'spam_checker/index.html', {'form': form})

def report(request):
    # You can customize this logic as needed
    return render(request, 'spam_checker/report.html')