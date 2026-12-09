from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Employee, Payroll

MONTHS = [
    ('فروردین', 'فروردین'), ('اردیبهشت', 'اردیبهشت'), ('خرداد', 'خرداد'),
    ('تیر', 'تیر'), ('مرداد', 'مرداد'), ('شهریور', 'شهریور'),
    ('مهر', 'مهر'), ('آبان', 'آبان'), ('آذر', 'آذر'),
    ('دی', 'دی'), ('بهمن', 'بهمن'), ('اسفند', 'اسفند'),
]

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['first_name', 'last_name', 'national_id', 'social_security_number', 'position', 'employee_code']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'national_id': forms.TextInput(attrs={'class': 'form-control'}),
            'social_security_number': forms.TextInput(attrs={'class': 'form-control'}),
            'position': forms.TextInput(attrs={'class': 'form-control'}),
            'employee_code': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class PayrollForm(forms.ModelForm):
    employee_code_input = forms.IntegerField(
        label="کد پرسنلی",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'id': 'employee_code_input', 'placeholder': 'کد پرسنلی را وارد کنید'})
    )
    month = forms.ChoiceField(choices=MONTHS, label="ماه", widget=forms.Select(attrs={'class': 'form-control'}))

    class Meta:
        model = Payroll
        fields = ['year', 'base_salary', 'total_benefits_amount', 'total_deductions_amount']
        widgets = {
            'year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'مثال: ۱۴۰۳'}),
            'base_salary': forms.NumberInput(attrs={'class': 'form-control benefit-input'}),
            'total_benefits_amount': forms.NumberInput(attrs={'class': 'form-control benefit-input'}),
            'total_deductions_amount': forms.NumberInput(attrs={'class': 'form-control deduction-input'}),
        }

# --- فرم‌های اختصاصی برای فارسی‌سازی و استایل‌دهی ---
class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = "نام کاربری"
        self.fields['password1'].label = "رمز عبور"
        self.fields['password2'].label = "تکرار رمز عبور"
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = "نام کاربری"
        self.fields['password'].label = "رمز عبور"
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})