from django.shortcuts import render
from django.utils import timezone
from django.db.models import Count, Q
from datetime import datetime, timedelta
from .models import Attendance
from employees.models import Employee

def attendance_page(request):
    # Get current month
    today = timezone.now().date()
    current_month = today.month
    current_year = today.year

    # Get month start and end
    month_start = today.replace(day=1)
    month_end = (month_start + timedelta(days=32)).replace(day=1) - timedelta(days=1)

    # Get attendance data for current month
    attendance_records = Attendance.objects.filter(
        date__month=current_month,
        date__year=current_year
    ).select_related('employee')

    # Calculate daily attendance summary
    daily_summary = []
    current_date = month_start

    while current_date <= month_end:
        day_records = attendance_records.filter(date=current_date)
        total_attendance = day_records.count()
        attended_on_time = day_records.filter(status='present', check_in_time__lte='09:00:00').count()
        attended_late = day_records.filter(status='present', check_in_time__gt='09:00:00').count()
        absent = day_records.filter(status='absent').count()

        if total_attendance > 0:  # Only show days with attendance records
            daily_summary.append({
                'date': current_date,
                'total_attendance': total_attendance,
                'attended_on_time': attended_on_time,
                'attended_late': attended_late,
                'absent': absent,
            })

        current_date += timedelta(days=1)

    # Sort by date (most recent first)
    daily_summary.sort(key=lambda x: x['date'], reverse=True)

    context = {
        'daily_summary': daily_summary,
        'current_month': today.strftime('%B'),
        'current_year': current_year,
    }

    return render(request, 'attendance/attendance.html', context)

def attendance_detail(request, date_str):
    # Parse the date
    date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()

    # Get attendance records for this date
    attendance_records = Attendance.objects.filter(
        date=date_obj
    ).select_related('employee').order_by('check_in_time')

    context = {
        'date': date_obj,
        'attendance_records': attendance_records,
    }

    return render(request, 'attendance/attendance_detail.html', context)
