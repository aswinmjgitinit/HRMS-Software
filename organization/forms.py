from django import forms
from .models import Branch, Team, Company
from employees.models import Department
from employees.models import Employee

class BranchForm(forms.ModelForm):
    class Meta:
        model = Branch
        fields = ['company', 'name', 'address', 'phone', 'email', 'manager']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make manager field show only active employees
        self.fields['manager'].queryset = Employee.objects.filter(employment_status='active')

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'description', 'manager']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make manager field show only active employees
        self.fields['manager'].queryset = Employee.objects.filter(employment_status='active')

class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['name', 'description', 'department', 'branch', 'team_lead', 'members']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'members': forms.SelectMultiple(attrs={'size': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make team_lead field show only active employees
        self.fields['team_lead'].queryset = Employee.objects.filter(employment_status='active')
        self.fields['members'].queryset = Employee.objects.filter(employment_status='active')

class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['name', 'description', 'address', 'phone', 'email', 'website', 'established_date', 'logo']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'address': forms.Textarea(attrs={'rows': 3}),
            'established_date': forms.DateInput(attrs={'type': 'date'}),
        }