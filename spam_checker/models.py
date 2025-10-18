from django.db import models

class EmailTest(models.Model):
    email_address = models.EmailField(unique=True)
    test_date = models.DateTimeField(auto_now_add=True)
    result = models.CharField(max_length=255)
    is_spam = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.email_address} - {'Spam' if self.is_spam else 'Not Spam'}"

class SpamReport(models.Model):
    email_test = models.ForeignKey(EmailTest, on_delete=models.CASCADE)
    report_date = models.DateTimeField(auto_now_add=True)
    details = models.TextField()

    def __str__(self):
        return f"Report for {self.email_test.email_address} on {self.report_date}"