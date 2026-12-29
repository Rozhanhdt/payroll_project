from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.db.models import ProtectedError
from django.test import TestCase

from .models import Employee, Payroll


def make_employee(user, code=1001, national_id='0012345678'):
    return Employee.objects.create(
        user=user,
        first_name='Ali',
        last_name='Rezaei',
        national_id=national_id,
        social_security_number='12345678',
        position='Engineer',
        employee_code=code,
    )


class EmployeeUniquenessTests(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user('user_a', password='x')
        self.user_b = User.objects.create_user('user_b', password='x')

    def test_same_employee_code_allowed_for_different_users(self):
        make_employee(self.user_a)
        # Must not raise: uniqueness is scoped per owner.
        make_employee(self.user_b)

    def test_duplicate_employee_code_rejected_for_same_user(self):
        make_employee(self.user_a)
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                make_employee(self.user_a, national_id='0098765432')

    def test_national_id_must_be_10_digits(self):
        employee = Employee(
            user=self.user_a,
            first_name='Ali',
            last_name='Rezaei',
            national_id='123',
            social_security_number='1',
            position='Engineer',
            employee_code=2002,
        )
        with self.assertRaises(ValidationError):
            employee.full_clean()


class PayrollTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('owner', password='x')
        self.employee = make_employee(self.user)

    def make_payroll(self, **overrides):
        defaults = dict(
            user=self.user,
            employee=self.employee,
            month='مهر',
            year='1405',
            base_salary=100_000_000,
            total_benefits_amount=20_000_000,
            total_deductions_amount=15_000_000,
        )
        defaults.update(overrides)
        return Payroll.objects.create(**defaults)

    def test_net_payable(self):
        payroll = self.make_payroll()
        self.assertEqual(payroll.net_payable, 105_000_000)

    def test_duplicate_period_rejected(self):
        self.make_payroll()
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_payroll()

    def test_employee_with_payroll_cannot_be_deleted(self):
        self.make_payroll()
        with self.assertRaises(ProtectedError):
            self.employee.delete()

    def test_negative_amounts_rejected(self):
        payroll = Payroll(
            user=self.user,
            employee=self.employee,
            month='آبان',
            year='1405',
            base_salary=-1,
        )
        with self.assertRaises(ValidationError):
            payroll.full_clean()
