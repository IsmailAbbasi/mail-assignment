from django.test import TestCase
from .models import DeliverabilityReport

class DeliverabilityReportTests(TestCase):

    def setUp(self):
        DeliverabilityReport.objects.create(email='test@example.com', status='delivered', score=95)

    def test_report_creation(self):
        report = DeliverabilityReport.objects.get(email='test@example.com')
        self.assertEqual(report.status, 'delivered')
        self.assertEqual(report.score, 95)

    def test_report_str(self):
        report = DeliverabilityReport.objects.get(email='test@example.com')
        self.assertEqual(str(report), 'test@example.com - delivered - 95')