from django.shortcuts import render, redirect

from django.http import HttpResponse

from .models import ExampleModel

def home(request):
    return HttpResponse("Hello, Django!")

def second(request):
    return render(request, 'second.html')

def upload_profile_pic(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        profile_pic = request.FILES.get('profile_pic')

        from .models import User_details
        user = User_details(name=name, age=age, profile_pic=profile_pic)
        user.save()

        return redirect('home')

    return render(request, 'upload.html')

def user_details(request):
    users = ExampleModel.objects.all()
    return render(request, 'user_details.html', {'users': users})