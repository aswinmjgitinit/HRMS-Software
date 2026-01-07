from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Payroll
from .forms import PayrollForm
from employees.models import Employee

def payrolls_page(request):
    # Get filter parameters
    status_filter = request.GET.get('status', 'all')
    month_filter = request.GET.get('month', '')

    # Filter payrolls
    payrolls = Payroll.objects.all().select_related('employee')

    if status_filter != 'all':
        payrolls = payrolls.filter(status=status_filter)

    if month_filter:
        year, month = month_filter.split('-')
        payrolls = payrolls.filter(
            pay_period_start__year=year,
            pay_period_start__month=month
        )

    # Order by most recent first
    payrolls = payrolls.order_by('-pay_period_end')

    # Pagination
    paginator = Paginator(payrolls, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'status_filter': status_filter,
        'month_filter': month_filter,
        'total_payrolls': payrolls.count(),
    }

    return render(request, 'payrolls/payrolls.html', context)

def edit_payroll(request, payroll_id):
    payroll = get_object_or_404(Payroll, id=payroll_id)

    if request.method == 'POST':
        form = PayrollForm(request.POST, instance=payroll)
        if form.is_valid():
            payroll = form.save()
            messages.success(request, f'Payroll for {payroll.employee.first_name} updated successfully!')
            return redirect('payrolls')
    else:
        form = PayrollForm(instance=payroll)

    context = {
        'form': form,
        'payroll': payroll,
        'title': 'Edit Payroll',
    }

    return render(request, 'payrolls/payroll_form.html', context)

def approve_payroll(request, payroll_id):
    payroll = get_object_or_404(Payroll, id=payroll_id)
    payroll.status = 'approved'
    payroll.save()
    messages.success(request, f'Payroll for {payroll.employee.first_name} approved!')
    return redirect('payrolls')

def reject_payroll(request, payroll_id):
    payroll = get_object_or_404(Payroll, id=payroll_id)
    payroll.status = 'cancelled'
    payroll.save()
    messages.success(request, f'Payroll for {payroll.employee.first_name} cancelled!')
    return redirect('payrolls')

def disapprove_payroll(request, payroll_id):
    payroll = get_object_or_404(Payroll, id=payroll_id)
    payroll.status = 'pending'
    payroll.full_clean()
    payroll.save()
    messages.success(request, f'Payroll for {payroll.employee.first_name} disapproved!')
    return redirect('payrolls')

def reconsider_payroll(request, payroll_id):
    payroll = get_object_or_404(Payroll, id=payroll_id)
    payroll.status = 'pending'
    payroll.full_clean()
    payroll.save()
    messages.success(request, f'Payroll for {payroll.employee.first_name} reconsidered!')
    return redirect('payrolls')
