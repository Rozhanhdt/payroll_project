from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('', views.employee_list, name='employee_list'),
    path('employee/add/', views.employee_create, name='employee_add'),
    path('employee/edit/<int:pk>/', views.employee_edit, name='employee_edit'),
    path('employee/delete/<int:pk>/', views.employee_delete, name='employee_delete'),
    path('payroll/create/', views.payroll_form_view, name='payroll_create'),
    path('payroll/ajax/get-employee/', views.get_employee_ajax, name='get_employee_ajax'),
    path('payroll/pdf/<int:payroll_id>/', views.generate_payroll_pdf, name='generate_payroll_pdf'),
]