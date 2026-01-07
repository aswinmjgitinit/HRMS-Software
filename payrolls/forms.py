from django import forms
from .models import Payroll

class PayrollForm(forms.ModelForm):
    class Meta:
        model = Payroll
        fields = [
            'employee', 'pay_period_start', 'pay_period_end', 'basic_salary',
            'gross_salary', 'total_deductions', 'net_salary', 'status',
            'payment_date', 'notes'
        ]
        widgets = {
            'pay_period_start': forms.DateInput(attrs={'type': 'date'}),
            'pay_period_end': forms.DateInput(attrs={'type': 'date'}),
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Calculate net salary when gross or deductions change
        if self.instance and self.instance.pk:
            self.fields['net_salary'].initial = self.instance.gross_salary - self.instance.total_deductions