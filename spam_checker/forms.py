from django import forms

class SpamCheckForm(forms.Form):
    email = forms.EmailField(label='Your Email')
    subject = forms.CharField(label='Subject', max_length=255)
    message = forms.CharField(label='Message', widget=forms.Textarea)