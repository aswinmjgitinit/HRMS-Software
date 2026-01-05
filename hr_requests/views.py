from django.shortcuts import render

def hr_request_page(request):
    return render(request, 'hr_requests/requests.html')

