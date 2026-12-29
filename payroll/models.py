from django.conf import settings
from django.core.validators import MinValueValidator, RegexValidator
from django.db import models

national_id_validator = RegexValidator(
    regex=r'^\d{10}$',
    message='National ID must be exactly 10 digits.',
)


class Employee(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='employees',
        verbose_name="کاربر سیستم",
    )
    first_name = models.CharField(max_length=100, verbose_name="نام")
    last_name = models.CharField(max_length=100, verbose_name="نام خانوادگی")
    national_id = models.CharField(
        max_length=10,
        validators=[national_id_validator],
        verbose_name="کد ملی",
    )
    social_security_number = models.CharField(max_length=20, verbose_name="شماره بیمه")
    position = models.CharField(max_length=100, verbose_name="سمت شغلی")
    employee_code = models.PositiveIntegerField(verbose_name="کد پرسنلی")

    class Meta:
        constraints = [
            # Uniqueness is scoped per owner. A global unique constraint
            # breaks multi-tenancy: a second user could not register an
            # employee with the same code, and the resulting error would
            # leak that the record exists under another account.
            models.UniqueConstraint(
                fields=['user', 'employee_code'],
                name='unique_employee_code_per_user',
            ),
            models.UniqueConstraint(
                fields=['user', 'national_id'],
                name='unique_national_id_per_user',
            ),
        ]
        indexes = [
            models.Index(fields=['user', 'employee_code']),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.employee_code})"


class Payroll(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='payrolls',
        verbose_name="کاربر سیستم",
    )
    # PROTECT, not CASCADE: deleting an employee must never silently
    # destroy payroll history.
    employee = models.ForeignKey(
        Employee,
        on_delete=models.PROTECT,
        related_name='payrolls',
        verbose_name="کارمند",
    )
    month = models.CharField(max_length=20, verbose_name="ماه")
    year = models.CharField(max_length=10, verbose_name="سال")

    base_salary = models.DecimalField(
        max_digits=12, decimal_places=0, default=0,
        validators=[MinValueValidator(0)],
        verbose_name="حقوق پایه",
    )
    total_benefits_amount = models.DecimalField(
        max_digits=12, decimal_places=0, default=0,
        validators=[MinValueValidator(0)],
        verbose_name="مجموع مزایا",
    )
    total_deductions_amount = models.DecimalField(
        max_digits=12, decimal_places=0, default=0,
        validators=[MinValueValidator(0)],
        verbose_name="مجموع کسورات",
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['employee', 'month', 'year'],
                name='unique_payroll_per_employee_period',
            ),
        ]

    @property
    def net_payable(self):
        return (self.base_salary + self.total_benefits_amount) - self.total_deductions_amount

    def __str__(self):
        return f"فیش حقوقی {self.employee} - {self.month} {self.year}"
