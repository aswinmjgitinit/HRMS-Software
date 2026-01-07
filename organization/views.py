from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.utils import timezone
from .models import Company, Branch, Team
from employees.models import Department
from employees.models import Employee
from .forms import BranchForm, DepartmentForm, TeamForm
from employees.forms import PositionForm

def organization_page(request):
    # Get the active tab from URL parameter
    active_tab = request.GET.get('tab', 'branches')

    context = {
        'active_tab': active_tab,
    }

    if active_tab == 'branches':
        return branches_view(request, context)
    elif active_tab == 'departments':
        return departments_view(request, context)
    elif active_tab == 'positions':
        return positions_view(request, context)
    else:
        return branches_view(request, context)

def branches_view(request, context=None):
    if context is None:
        context = {}

    # Get search query
    search_query = request.GET.get('search', '')

    # Filter branches
    branches = Branch.objects.all()

    if search_query:
        branches = branches.filter(
            Q(name__icontains=search_query) |
            Q(address__icontains=search_query) |
            Q(email__icontains=search_query)
        )

    # Add employee count to each branch
    branches_with_count = []
    for branch in branches:
        # Count employees in teams that belong to this branch
        employee_count = Employee.objects.filter(
            teams__branch=branch
        ).distinct().count()
        branch.employee_count = employee_count
        branches_with_count.append(branch)

    # Pagination
    paginator = Paginator(branches_with_count, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context.update({
        'page_obj': page_obj,
        'search_query': search_query,
        'total_branches': branches.count(),
        'active_tab': 'branches',
    })

    return render(request, 'organization/organization.html', context)

def departments_view(request, context=None):
    if context is None:
        context = {}

    departments = Department.objects.all().prefetch_related('position_set')

    context.update({
        'departments': departments,
        'active_tab': 'departments',
    })

    return render(request, 'organization/organization.html', context)

def positions_view(request, context=None):
    if context is None:
        context = {}

    from employees.models import Position
    positions = Position.objects.all().select_related('department')

    context.update({
        'positions': positions,
        'active_tab': 'positions',
    })

    return render(request, 'organization/organization.html', context)

def add_branch(request):
    if request.method == 'POST':
        form = BranchForm(request.POST)
        if form.is_valid():
            branch = form.save()
            messages.success(request, f'Branch "{branch.name}" added successfully!')
            return redirect('organization')
        else:
            try:
                with open('organization_form_errors.log', 'a', encoding='utf-8') as fh:
                    fh.write(f"{timezone.now().isoformat()} ADD_BRANCH_ERRORS: {form.errors.as_json()}\n")
            except Exception:
                pass
    else:
        form = BranchForm()

    context = {
        'form': form,
        'title': 'Add New Branch',
    }
    return render(request, 'organization/branch_form.html', context)

def edit_branch(request, branch_id):
    branch = get_object_or_404(Branch, id=branch_id)

    if request.method == 'POST':
        form = BranchForm(request.POST, instance=branch)
        if form.is_valid():
            branch = form.save()
            messages.success(request, f'Branch "{branch.name}" updated successfully!')
            return redirect('organization')
        else:
            try:
                with open('organization_form_errors.log', 'a', encoding='utf-8') as fh:
                    fh.write(f"{timezone.now().isoformat()} EDIT_BRANCH_ERRORS (id={branch_id}): {form.errors.as_json()}\n")
            except Exception:
                pass
    else:
        form = BranchForm(instance=branch)

    context = {
        'form': form,
        'branch': branch,
        'title': 'Edit Branch',
    }
    return render(request, 'organization/branch_form.html', context)

def delete_branch(request, branch_id):
    branch = get_object_or_404(Branch, id=branch_id)
    
    if request.method == 'POST':
        branch_name = branch.name
        branch.delete()
        messages.success(request, f'Branch "{branch_name}" deleted successfully!')
        return redirect('organization')
    
    context = {
        'branch': branch,
        'title': 'Delete Branch',
    }
    return render(request, 'organization/delete_branch.html', context)

def add_department(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            department = form.save()
            messages.success(request, f'Department "{department.name}" added successfully!')
            return redirect('organization')
    else:
        form = DepartmentForm()

    context = {
        'form': form,
        'title': 'Add New Department',
    }
    return render(request, 'organization/department_form.html', context)

def edit_department(request, department_id):
    from employees.models import Department as DeptModel
    department = get_object_or_404(DeptModel, id=department_id)

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            department = form.save()
            messages.success(request, f'Department "{department.name}" updated successfully!')
            return redirect('organization')
    else:
        form = DepartmentForm(instance=department)

    context = {
        'form': form,
        'department': department,
        'title': 'Edit Department',
    }
    return render(request, 'organization/department_form.html', context)

def add_position(request):
    if request.method == 'POST':
        form = PositionForm(request.POST)
        if form.is_valid():
            position = form.save()
            messages.success(request, f'Position "{position.title}" added successfully!')
            return redirect('organization')
    else:
        form = PositionForm()

    context = {
        'form': form,
        'title': 'Add New Position',
    }
    return render(request, 'organization/position_form.html', context)

def edit_position(request, position_id):
    from employees.models import Position as PosModel
    position = get_object_or_404(PosModel, id=position_id)

    if request.method == 'POST':
        form = PositionForm(request.POST, instance=position)
        if form.is_valid():
            position = form.save()
            messages.success(request, f'Position "{position.title}" updated successfully!')
            return redirect('organization')
    else:
        form = PositionForm(instance=position)

    context = {
        'form': form,
        'position': position,
        'title': 'Edit Position',
    }
    return render(request, 'organization/position_form.html', context)
