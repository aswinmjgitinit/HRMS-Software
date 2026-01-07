from django.db import models
from employees.models import Employee

class DashboardWidget(models.Model):
    WIDGET_TYPE_CHOICES = [
        ('employee_count', 'Employee Count'),
        ('attendance_today', 'Today\'s Attendance'),
        ('pending_requests', 'Pending Requests'),
        ('upcoming_events', 'Upcoming Events'),
        ('payroll_summary', 'Payroll Summary'),
        ('leave_balance', 'Leave Balance'),
    ]

    title = models.CharField(max_length=100)
    widget_type = models.CharField(max_length=30, choices=WIDGET_TYPE_CHOICES)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, null=True, blank=True)  # For personalized dashboards
    position_x = models.PositiveIntegerField(default=0)
    position_y = models.PositiveIntegerField(default=0)
    width = models.PositiveIntegerField(default=1)
    height = models.PositiveIntegerField(default=1)
    is_visible = models.BooleanField(default=True)
    refresh_interval = models.PositiveIntegerField(default=300)  # seconds
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['position_y', 'position_x']

    def __str__(self):
        return f"{self.title} ({self.widget_type})"

class Announcement(models.Model):
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]

    title = models.CharField(max_length=200)
    content = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    author = models.ForeignKey(Employee, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    publish_date = models.DateTimeField()
    expiry_date = models.DateTimeField(null=True, blank=True)
    target_audience = models.ManyToManyField('employees.Department', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-publish_date']

    def __str__(self):
        return self.title
