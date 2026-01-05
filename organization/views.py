from django.shortcuts import render

from django.shortcuts import render

def organization_page(request):
    return render(request, 'organization/organization.html')
