from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
import json
from django.utils import timezone
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Employee, Department, Position
from .forms import EmployeeForm

def employees_page(request):
    # Get search query
    search_query = request.GET.get('search', '')

    # Filter employees based on search
    employees = Employee.objects.filter(employment_status='active').order_by('employee_id')

    if search_query:
        employees = employees.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(employee_id__icontains=search_query)
        )

    # Pagination
    paginator = Paginator(employees, 10)  # Show 10 employees per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'total_employees': employees.count(),
    }

    return render(request, 'employees/employees.html', context)

def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            employee = form.save()
            messages.success(request, f'Employee {employee.first_name} {employee.last_name} added successfully!')
            return redirect('employees')
        else:
            # Persist form errors to a log file for debugging
            try:
                with open('employee_form_errors.log', 'a', encoding='utf-8') as fh:
                    fh.write(f"{timezone.now().isoformat()} ADD_ERRORS: {form.errors.as_json()}\n")
            except Exception:
                pass
    else:
        form = EmployeeForm()

    context = {
        'form': form,
        'title': 'Add New Employee',
    }
    return render(request, 'employees/employee_form.html', context)

def edit_employee(request, employee_id):
    employee = get_object_or_404(Employee, employee_id=employee_id)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES, instance=employee)
        if form.is_valid():
            employee = form.save()
            messages.success(request, f'Employee {employee.first_name} {employee.last_name} updated successfully!')
            return redirect('employees')
        else:
            # Persist form errors to a log file for debugging
            try:
                with open('employee_form_errors.log', 'a', encoding='utf-8') as fh:
                    fh.write(f"{timezone.now().isoformat()} EDIT_ERRORS (id={employee_id}): {form.errors.as_json()}\n")
            except Exception:
                pass
    else:
        form = EmployeeForm(instance=employee)

    context = {
        'form': form,
        'employee': employee,
        'title': 'Edit Employee',
    }
    return render(request, 'employees/employee_form.html', context)

def archived_employees(request):
    # Get archived/inactive employees
    employees = Employee.objects.filter(employment_status__in=['inactive', 'terminated'])

    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        employees = employees.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(employee_id__icontains=search_query)
        )

    # Pagination
    paginator = Paginator(employees, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'total_employees': employees.count(),
        'is_archived': True,
    }

    return render(request, 'employees/employees.html', context)

