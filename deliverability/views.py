from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.utils import timezone
from django.conf import settings
from .models import DeliverabilityTest, InboxResult
from .gmail_checker import check_email_in_inbox
import uuid

def index(request):
    test_inboxes = settings.GMAIL_TEST_INBOXES
    context = {'test_inboxes': test_inboxes}
    return render(request, 'deliverability/index.html', context)

def start_test(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        test_code = str(uuid.uuid4())[:8].upper()
        
        test = DeliverabilityTest.objects.create(
            test_code=test_code,
            user_email=email,
            status='pending'
        )
        
        return redirect('deliverability:check_status', test_code=test_code)
    
    return redirect('deliverability:index')

def check_status(request, test_code):
    test = get_object_or_404(DeliverabilityTest, test_code=test_code)
    context = {'test': test}
    return render(request, 'deliverability/check_status.html', context)

def process_test(request, test_code):
    """API endpoint to trigger test processing with REAL Gmail checking"""
    test = get_object_or_404(DeliverabilityTest, test_code=test_code)
    
    if test.status == 'pending':
        test.status = 'processing'
        test.save()
        
        test_inboxes = settings.GMAIL_TEST_INBOXES
        
        # REAL Gmail API checking
        for inbox in test_inboxes:
            try:
                result = check_email_in_inbox(inbox, test_code)
                InboxResult.objects.create(
                    test=test,
                    inbox_email=inbox,
                    received=result['received'],
                    folder=result['folder']
                )
            except Exception as e:
                print(f"Error checking {inbox}: {str(e)}")
                # Create a failed result
                InboxResult.objects.create(
                    test=test,
                    inbox_email=inbox,
                    received=False,
                    folder='not_received'
                )
        
        test.status = 'completed'
        test.completed_at = timezone.now()
        test.save()
    
    return JsonResponse({
        'status': test.status,
        'test_code': test.test_code
    })

def view_report(request, test_code):
    test = get_object_or_404(DeliverabilityTest, test_code=test_code)
    results = test.results.all()
    
    total_inboxes = results.count()
    delivered_count = results.filter(received=True).count()
    score = (delivered_count / total_inboxes * 100) if total_inboxes > 0 else 0
    
    context = {
        'test': test,
        'results': results,
        'score': score,
        'delivered_count': delivered_count,
        'total_inboxes': total_inboxes,
    }
    return render(request, 'deliverability/report.html', context)