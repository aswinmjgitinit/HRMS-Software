from django.shortcuts import render

def attendance_page(request):
    return render(request, 'attendance/attendance.html')
