from django.test import TestCase
from django.contrib.auth.models import User
from .models import EmployeeProfile

class EmployeeRegistrationTest(TestCase):
    def test_employee_id_generation(self):
        # Create first employee
        user1 = User.objects.create_user(username='testemp1', password='password123')
        profile1 = EmployeeProfile.objects.create(user=user1, position='Manager', department='HR')
        
        # Adjust expected value based on existing DB if needed, but in test case it starts fresh
        # Actually, let's check current count to be safe, or just check format
        self.assertTrue(profile1.employee_id.startswith('EMP'))
        self.assertEqual(len(profile1.employee_id), 6)
        
        # Create second employee
        user2 = User.objects.create_user(username='testemp2', password='password123')
        profile2 = EmployeeProfile.objects.create(user=user2, position='Staff', department='Service')
        
        # Verify sequential order
        num1 = int(profile1.employee_id[3:])
        num2 = int(profile2.employee_id[3:])
        self.assertEqual(num2, num1 + 1)
        self.assertEqual(profile2.employee_id, f"EMP{str(num1 + 1).zfill(3)}")
