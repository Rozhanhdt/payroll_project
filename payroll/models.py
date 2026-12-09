from django.db import models
from django.contrib.auth.models import User

class Employee(models.Model):
    # این خط اضافه شد تا هر کارمند متعلق به یک کاربر باشه
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, verbose_name="کاربر سیستم")
    first_name = models.CharField(max_length=100, verbose_name="نام")
    last_name = models.CharField(max_length=100, verbose_name="نام خانوادگی")
    national_id = models.CharField(max_length=10, unique=True, verbose_name="کد ملی")
    social_security_number = models.CharField(max_length=20, verbose_name="شماره بیمه")
    position = models.CharField(max_length=100, verbose_name="سمت شغلی")
    employee_code = models.PositiveIntegerField(unique=True, verbose_name="کد پرسنلی")

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.employee_code})"

class Payroll(models.Model):
    # فیش حقوقی هم متعلق به کاربره
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, verbose_name="کاربر سیستم")
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name="کارمند")
    month = models.CharField(max_length=20, verbose_name="ماه")
    year = models.CharField(max_length=10, verbose_name="سال")
    
    base_salary = models.DecimalField(max_digits=12, decimal_places=0, default=0, verbose_name="حقوق پایه")
    total_benefits_amount = models.DecimalField(max_digits=12, decimal_places=0, default=0, verbose_name="مجموع مزایا")
    total_deductions_amount = models.DecimalField(max_digits=12, decimal_places=0, default=0, verbose_name="مجموع کسورات")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    @property
    def net_payable(self):
        # محاسبه دقیق: (حقوق پایه + مجموع مزایا) - مجموع کسورات
        return (self.base_salary + self.total_benefits_amount) - self.total_deductions_amount

    def __str__(self):
        return f"فیش حقوقی {self.employee} - {self.month} {self.year}"