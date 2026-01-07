from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import datetime, timedelta
from employees.models import Employee
from attendance.models import Attendance
from payrolls.models import Payroll
from hr_requests.models import LeaveRequest, OvertimeRequest
from calendarapp.models import Holiday, Event
from organization.models import Company

def dashboard_page(request):
    # Get current user (assuming employee profile exists)
    try:
        employee = Employee.objects.filter(employment_status='active').first()  # Get first active employee for demo
    except Employee.DoesNotExist:
        employee = None

    # Get current date info
    today = timezone.now().date()
    current_month = today.month
    current_year = today.year

    # Check if today is a holiday
    is_today_holiday = Holiday.objects.filter(date=today).exists()

    # Get company info
    try:
        company = Company.objects.first()
    except Company.DoesNotExist:
        company = None

    # Employee statistics
    total_employees = Employee.objects.filter(employment_status='active').count()

    # Attendance data for current month
    month_start = today.replace(day=1)
    month_end = (month_start + timedelta(days=32)).replace(day=1) - timedelta(days=1)

    if employee:
        # Personal attendance data
        personal_attendance = Attendance.objects.filter(
            employee=employee,
            date__month=current_month,
            date__year=current_year
        )

        attended_days = personal_attendance.filter(status='present').count()
        absent_days = personal_attendance.filter(status='absent').count()
        late_days = personal_attendance.filter(status='late').count()

        # Calculate working hours
        total_hours = personal_attendance.aggregate(
            total_hours=Sum('working_hours')
        )['total_hours'] or 0

        # Expected working hours (assuming 8 hours per day for attended days)
        expected_hours = attended_days * 8
        hours_difference = total_hours - expected_hours

        # Salary info
        try:
            latest_payroll = Payroll.objects.filter(
                employee=employee
            ).order_by('-pay_period_end').first()
            current_salary = latest_payroll.net_salary if latest_payroll else employee.salary
        except:
            current_salary = employee.salary
    else:
        attended_days = 0
        absent_days = 0
        late_days = 0
        total_hours = 0
        hours_difference = 0
        current_salary = 0

    # Pay day calculation (assuming 1st of every month)
    next_payday = today.replace(day=1) + timedelta(days=32)
    next_payday = next_payday.replace(day=1)
    days_to_payday = (next_payday - today).days

    # Progress percentage for pay day
    days_in_month = (next_payday - (next_payday - timedelta(days=32))).days
    progress_percentage = ((days_in_month - days_to_payday) / days_in_month) * 100

    # Month statistics
    workdays_in_month = 0
    weekends_in_month = 0
    holidays_in_month = 0

    current_date = month_start
    while current_date <= month_end:
        if current_date.weekday() >= 5:  # Saturday = 5, Sunday = 6
            weekends_in_month += 1
        elif Holiday.objects.filter(date=current_date).exists():
            holidays_in_month += 1
        else:
            workdays_in_month += 1
        current_date += timedelta(days=1)

    # Pending requests
    pending_leaves = LeaveRequest.objects.filter(status='pending').count()
    pending_overtime = OvertimeRequest.objects.filter(status='pending').count()
    total_pending_requests = pending_leaves + pending_overtime

    # Upcoming events
    upcoming_events = Event.objects.filter(
        start_date__gte=today
    ).order_by('start_date')[:3]

    # Recent announcements
    from dashboard.models import Announcement
    recent_announcements = Announcement.objects.filter(
        is_active=True,
        publish_date__lte=timezone.now()
    ).order_by('-publish_date')[:3]

    context = {
        'employee': employee,
        'company': company,
        'is_today_holiday': is_today_holiday,
        'total_employees': total_employees,
        'attended_days': attended_days,
        'absent_days': absent_days,
        'late_days': late_days,
        'total_hours': total_hours,
        'hours_difference': hours_difference,
        'current_salary': current_salary,
        'days_to_payday': days_to_payday,
        'progress_percentage': progress_percentage,
        'workdays_in_month': workdays_in_month,
        'weekends_in_month': weekends_in_month,
        'holidays_in_month': holidays_in_month,
        'total_pending_requests': total_pending_requests,
        'upcoming_events': upcoming_events,
        'recent_announcements': recent_announcements,
        'current_month_name': today.strftime('%B'),
        'current_year': current_year,
    }

    return render(request, 'dashboard/dashboard.html', context)

def logout_page(request):
    logout(request)
    return render(request, 'dashboard/logout.html')

