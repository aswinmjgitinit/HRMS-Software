from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import LeaveRequest, OvertimeRequest, LeaveType
from .forms import LeaveRequestForm, OvertimeRequestForm

def hr_request_page(request):
    # Get all pending requests
    leave_requests = LeaveRequest.objects.all().select_related('employee', 'leave_type')
    overtime_requests = OvertimeRequest.objects.all().select_related('employee')

    # Combine all requests for display
    all_requests = []

    for leave in leave_requests:
        all_requests.append({
            'id': leave.id,
            'type': 'leave',
            'employee': leave.employee,
            'request_type': leave.leave_type.name,
            'start_date': leave.start_date,
            'end_date': leave.end_date,
            'status': leave.status,
            'created_at': leave.created_at,
        })

    for overtime in overtime_requests:
        all_requests.append({
            'id': overtime.id,
            'type': 'overtime',
            'employee': overtime.employee,
            'request_type': f'Overtime ({overtime.hours_requested} hours)',
            'start_date': overtime.date,
            'end_date': None,
            'status': overtime.status,
            'created_at': overtime.created_at,
        })

    # Sort by creation date (newest first)
    all_requests.sort(key=lambda x: x['created_at'], reverse=True)

    # Pagination
    paginator = Paginator(all_requests, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'total_requests': len(all_requests),
    }

    return render(request, 'hr_requests/requests.html', context)

def approve_request(request, request_type, request_id):
    if request_type == 'leave':
        leave_request = get_object_or_404(LeaveRequest, id=request_id)
        leave_request.status = 'approved'
        leave_request.save()
        messages.success(request, f'Leave request for {leave_request.employee.first_name} approved!')
    elif request_type == 'overtime':
        overtime_request = get_object_or_404(OvertimeRequest, id=request_id)
        overtime_request.status = 'approved'
        overtime_request.save()
        messages.success(request, f'Overtime request for {overtime_request.employee.first_name} approved!')

    return redirect('hr_requests')

def reject_request(request, request_type, request_id):
    if request_type == 'leave':
        leave_request = get_object_or_404(LeaveRequest, id=request_id)
        leave_request.status = 'rejected'
        leave_request.save()
        messages.success(request, f'Leave request for {leave_request.employee.first_name} rejected!')
    elif request_type == 'overtime':
        overtime_request = get_object_or_404(OvertimeRequest, id=request_id)
        overtime_request.status = 'rejected'
        overtime_request.save()
        messages.success(request, f'Overtime request for {overtime_request.employee.first_name} rejected!')

    return redirect('hr_requests')

def disapprove_request(request, request_type, request_id):
    if request_type == 'leave':
        leave_request = get_object_or_404(LeaveRequest, id=request_id)
        leave_request.status = 'pending'
        leave_request.save()
        messages.success(request, f'Leave request for {leave_request.employee.first_name} disapproved!')
    elif request_type == 'overtime':
        overtime_request = get_object_or_404(OvertimeRequest, id=request_id)
        overtime_request.status = 'pending'
        overtime_request.save()
        messages.success(request, f'Overtime request for {overtime_request.employee.first_name} disapproved!')

    return redirect('hr_requests')

