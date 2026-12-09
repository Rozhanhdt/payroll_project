from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.http import JsonResponse, HttpResponse
from django.template.loader import render_to_string
from django.db.models import Q
import os

# تنظیم مسیر GTK برای ویندوز (برای ساخت PDF)
os.environ['WEASYPRINT_DLL_DIRECTORIES'] = r'C:\Program Files\GTK3-Runtime Win64\bin'

from .models import Employee, Payroll
# اضافه کردن فرم‌های جدید برای فارسی‌سازی
from .forms import EmployeeForm, PayrollForm, CustomUserCreationForm 
import weasyprint

def register(request):
    if request.method == 'POST':
        # استفاده از فرم اختصاصی که ساختیم
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('employee_list')
    else:
        form = CustomUserCreationForm()
    return render(request, 'payroll/register.html', {'form': form})

@login_required
def employee_list(request):
    query = request.GET.get('q', '')
    # فقط کارمندان متعلق به کاربری که لاگین کرده رو نشون بده
    employees = Employee.objects.filter(user=request.user)
    
    if query:
        employees = employees.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(employee_code__icontains=query)
        )
    
    employees = employees.order_by('-id')
    return render(request, 'payroll/employee_list.html', {'employees': employees, 'query': query})

@login_required
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            # قبل از ذخیره، کارمند رو به کاربر لاگین شده نسبت بده
            employee = form.save(commit=False)
            employee.user = request.user
            employee.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'payroll/employee_form.html', {'form': form, 'title': 'افزودن کارمند جدید'})

@login_required
def employee_edit(request, pk):
    # فقط اجازه بده کاربر کارمند خودش رو ویرایش کنه
    employee = get_object_or_404(Employee, pk=pk, user=request.user)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'payroll/employee_form.html', {'form': form, 'title': 'ویرایش اطلاعات کارمند'})

@login_required
def employee_delete(request, pk):
    # فقط اجازه بده کاربر کارمند خودش رو حذف کنه
    employee = get_object_or_404(Employee, pk=pk, user=request.user)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    return render(request, 'payroll/employee_confirm_delete.html', {'employee': employee})

@login_required
def get_employee_ajax(request):
    code = request.GET.get('code')
    try:
        # فقط کارمندهای خود کاربر رو جستجو کن
        employee = Employee.objects.get(employee_code=code, user=request.user)
        return JsonResponse({
            'success': True,
            'full_name': f"{employee.first_name} {employee.last_name}",
            'national_id': employee.national_id,
            'social_security_number': employee.social_security_number,
            'position': employee.position
        })
    except Employee.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'کارمندی با این کد پرسنلی در لیست شما یافت نشد.'})

@login_required
def payroll_form_view(request):
    if request.method == 'POST':
        form = PayrollForm(request.POST)
        employee_code = request.POST.get('employee_code_input')
        try:
            # فقط کارمندهای خود کاربر رو پیدا کن
            employee = Employee.objects.get(employee_code=employee_code, user=request.user)
            if form.is_valid():
                payroll = form.save(commit=False)
                payroll.employee = employee
                payroll.user = request.user # فیش حقوقی رو هم به کاربر نسبت بده
                payroll.month = form.cleaned_data.get('month')
                payroll.save()
                return redirect('generate_payroll_pdf', payroll_id=payroll.id)
        except Employee.DoesNotExist:
            form.add_error(None, 'کد پرسنلی نامعتبر است یا متعلق به شما نیست.')
    else:
        form = PayrollForm()
    return render(request, 'payroll/payroll_form.html', {'form': form})

@login_required
def generate_payroll_pdf(request, payroll_id):
    # فقط اجازه بده کاربر PDF های خودش رو ببینه
    payroll = get_object_or_404(Payroll, pk=payroll_id, user=request.user)
    html_string = render_to_string('payroll/payroll_pdf.html', {'payroll': payroll})
    pdf_file = weasyprint.HTML(string=html_string, base_url=request.build_absolute_uri()).write_pdf()
    response = HttpResponse(pdf_file, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="payroll_{payroll.employee.employee_code}_{payroll.month}.pdf"'
    return response