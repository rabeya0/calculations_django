from django.db import models
from decimal import Decimal

class EmployeeSalary(models.Model):
    name = models.CharField(max_length=200)
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2)
    overtime_hours = models.IntegerField(default=0)
    hra_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    da_percent  = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    ta_percent  = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    overtime_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    bonus = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    gross_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def save(self, *args, **kwargs):
        # Calculate HRA, DA, TA
        hra = (self.hra_percent / Decimal(100)) * self.basic_salary
        da  = (self.da_percent / Decimal(100)) * self.basic_salary
        ta  = (self.ta_percent / Decimal(100)) * self.basic_salary

        # Overtime = hours * 100
        self.overtime_amount = Decimal(self.overtime_hours) * Decimal(100)

        # Gross salary
        self.gross_salary = self.basic_salary + hra + da + ta + self.bonus + self.overtime_amount

        super().save(*args, **kwargs)
