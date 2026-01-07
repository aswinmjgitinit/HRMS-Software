from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import date, timedelta
from employees.models import Employee, Department, Position
from organization.models import Company, Branch
from attendance.models import Attendance
from payrolls.models import Payroll
from hr_requests.models import LeaveRequest, OvertimeRequest, LeaveType
from calendarapp.models import Holiday, Event

class Command(BaseCommand):
    help = 'Populate the database with sample data for HRMS demo'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create company
        company, created = Company.objects.get_or_create(
            name='Stark Industries',
            defaults={
                'description': 'Leading technology company',
                'address': '123 Tech Street, Innovation City',
                'phone': '+1-555-0123',
                'email': 'info@starkindustries.com',
                'established_date': date(2020, 1, 1),
            }
        )

        # Create departments
        hr_dept, _ = Department.objects.get_or_create(
            name='Human Resources',
            defaults={'description': 'Manages employee relations and policies'}
        )

        it_dept, _ = Department.objects.get_or_create(
            name='Information Technology',
            defaults={'description': 'Handles technical infrastructure and development'}
        )

        finance_dept, _ = Department.objects.get_or_create(
            name='Finance',
            defaults={'description': 'Manages financial operations and reporting'}
        )

        # Create positions
        hr_manager_pos, _ = Position.objects.get_or_create(
            title='HR Manager',
            department=hr_dept,
            defaults={
                'salary_range_min': 60000,
                'salary_range_max': 80000,
                'description': 'Manages HR operations'
            }
        )

        developer_pos, _ = Position.objects.get_or_create(
            title='Software Developer',
            department=it_dept,
            defaults={
                'salary_range_min': 50000,
                'salary_range_max': 90000,
                'description': 'Develops software applications'
            }
        )

        accountant_pos, _ = Position.objects.get_or_create(
            title='Accountant',
            department=finance_dept,
            defaults={
                'salary_range_min': 45000,
                'salary_range_max': 65000,
                'description': 'Handles financial accounting'
            }
        )

        # Create branches
        main_branch, _ = Branch.objects.get_or_create(
            company=company,
            name='Main Office',
            defaults={
                'address': '123 Tech Street, Innovation City',
                'phone': '+1-555-0123',
                'email': 'main@starkindustries.com',
            }
        )

        # Create employees
        hr_manager, _ = Employee.objects.get_or_create(
            employee_id='EMP001',
            defaults={
                'first_name': 'Aswin',
                'last_name': 'MJ',
                'email': 'aswin.mj@starkindustries.com',
                'phone': '+1-555-0101',
                'date_of_birth': date(1990, 5, 15),
                'gender': 'M',
                'address': '456 Employee Lane, Tech City',
                'hire_date': date(2020, 6, 1),
                'position': hr_manager_pos,
                'salary': 75000,
                'employment_status': 'active',
            }
        )

        developer, _ = Employee.objects.get_or_create(
            employee_id='EMP002',
            defaults={
                'first_name': 'John',
                'last_name': 'Doe',
                'email': 'john.doe@starkindustries.com',
                'phone': '+1-555-0102',
                'date_of_birth': date(1988, 3, 20),
                'gender': 'M',
                'address': '789 Developer Ave, Code City',
                'hire_date': date(2021, 1, 15),
                'position': developer_pos,
                'salary': 70000,
                'employment_status': 'active',
            }
        )

        accountant, _ = Employee.objects.get_or_create(
            employee_id='EMP003',
            defaults={
                'first_name': 'Jane',
                'last_name': 'Smith',
                'email': 'jane.smith@starkindustries.com',
                'phone': '+1-555-0103',
                'date_of_birth': date(1992, 8, 10),
                'gender': 'F',
                'address': '321 Finance Blvd, Money City',
                'hire_date': date(2022, 3, 1),
                'position': accountant_pos,
                'salary': 55000,
                'employment_status': 'active',
            }
        )

        # Create leave types
        annual_leave, _ = LeaveType.objects.get_or_create(
            name='Annual Leave',
            defaults={
                'description': 'Regular annual vacation leave',
                'days_allowed_per_year': 25,
                'requires_approval': True,
            }
        )

        sick_leave, _ = LeaveType.objects.get_or_create(
            name='Sick Leave',
            defaults={
                'description': 'Medical leave for illness',
                'days_allowed_per_year': 10,
                'requires_approval': True,
            }
        )

        # Create some attendance records for current month
        today = timezone.now().date()
        current_month = today.month
        current_year = today.year

        # Get start of month
        month_start = today.replace(day=1)

        # Create attendance for the last 10 working days
        for i in range(10):
            attendance_date = today - timedelta(days=i)

            # Skip weekends for simplicity
            if attendance_date.weekday() >= 5:
                continue

            # HR Manager attendance
            Attendance.objects.get_or_create(
                employee=hr_manager,
                date=attendance_date,
                defaults={
                    'check_in_time': '09:00:00',
                    'check_out_time': '17:30:00',
                    'status': 'present',
                    'working_hours': 8.5,
                }
            )

            # Developer attendance (sometimes late)
            check_in = '09:15:00' if i % 3 == 0 else '08:45:00'
            status = 'late' if i % 3 == 0 else 'present'
            Attendance.objects.get_or_create(
                employee=developer,
                date=attendance_date,
                defaults={
                    'check_in_time': check_in,
                    'check_out_time': '17:00:00',
                    'status': status,
                    'working_hours': 8.0,
                }
            )

            # Accountant attendance (sometimes absent)
            if i % 4 != 0:  # Present most days
                Attendance.objects.get_or_create(
                    employee=accountant,
                    date=attendance_date,
                    defaults={
                        'check_in_time': '09:00:00',
                        'check_out_time': '17:00:00',
                        'status': 'present',
                        'working_hours': 8.0,
                    }
                )
            else:
                Attendance.objects.get_or_create(
                    employee=accountant,
                    date=attendance_date,
                    defaults={
                        'status': 'absent',
                        'working_hours': 0,
                    }
                )

        # Create payroll records
        Payroll.objects.get_or_create(
            employee=hr_manager,
            pay_period_start=month_start,
            pay_period_end=today,
            defaults={
                'basic_salary': 75000,
                'gross_salary': 75000,
                'total_deductions': 5625,  # 7.5% tax
                'net_salary': 69375,
                'status': 'approved',
            }
        )

        Payroll.objects.get_or_create(
            employee=developer,
            pay_period_start=month_start,
            pay_period_end=today,
            defaults={
                'basic_salary': 70000,
                'gross_salary': 70000,
                'total_deductions': 5250,  # 7.5% tax
                'net_salary': 64750,
                'status': 'pending',
            }
        )

        # Create some leave requests
        LeaveRequest.objects.get_or_create(
            employee=developer,
            leave_type=annual_leave,
            start_date=today + timedelta(days=30),
            end_date=today + timedelta(days=35),
            defaults={
                'days_requested': 6,
                'reason': 'Family vacation',
                'status': 'pending',
            }
        )

        # Create overtime request
        OvertimeRequest.objects.get_or_create(
            employee=accountant,
            date=today - timedelta(days=2),
            defaults={
                'hours_requested': 3.0,
                'reason': 'Year-end financial closing',
                'status': 'approved',
            }
        )

        # Create some holidays
        Holiday.objects.get_or_create(
            name='New Year',
            date=date(current_year, 1, 1),
            defaults={
                'is_national': True,
                'is_paid': True,
            }
        )

        Holiday.objects.get_or_create(
            name='Christmas',
            date=date(current_year, 12, 25),
            defaults={
                'is_national': True,
                'is_paid': True,
            }
        )

        # Create some events
        Event.objects.get_or_create(
            title='Team Building Event',
            start_date=today + timedelta(days=14),
            defaults={
                'description': 'Company team building activity',
                'event_type': 'meeting',
                'end_date': today + timedelta(days=14),
                'start_time': '10:00:00',
                'end_time': '16:00:00',
                'location': 'Main Conference Room',
                'is_all_day': False,
            }
        )

        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))