from django.shortcuts import render

def payrolls_page(request):
    return render(request, 'payrolls/payrolls.html')
