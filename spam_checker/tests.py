from django.test import TestCase
from .models import SpamReport

class SpamReportModelTest(TestCase):
    def setUp(self):
        SpamReport.objects.create(email='test@example.com', is_spam=True)

    def test_email_content(self):
        report = SpamReport.objects.get(email='test@example.com')
        self.assertEqual(report.email, 'test@example.com')

    def test_is_spam(self):
        report = SpamReport.objects.get(email='test@example.com')
        self.assertTrue(report.is_spam)