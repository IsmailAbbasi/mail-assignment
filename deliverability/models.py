from django.db import models
import uuid

class DeliverabilityTest(models.Model):
    test_code = models.CharField(max_length=20, unique=True, db_index=True)
    user_email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed')
    ], default='pending')
    
    def __str__(self):
        return f"Test {self.test_code} - {self.user_email}"

class InboxResult(models.Model):
    test = models.ForeignKey(DeliverabilityTest, on_delete=models.CASCADE, related_name='results')
    inbox_email = models.EmailField()
    received = models.BooleanField(default=False)
    folder = models.CharField(max_length=50, choices=[
        ('inbox', 'Inbox'),
        ('spam', 'Spam'),
        ('promotions', 'Promotions'),
        ('not_received', 'Not Received')
    ], default='not_received')
    checked_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.inbox_email} - {self.folder}"

class EmailReport(models.Model):
    email_address = models.EmailField()
    spam_score = models.FloatField()
    delivered = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.email_address} - Spam Score: {self.spam_score}"