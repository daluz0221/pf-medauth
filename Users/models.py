from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models

from .managers import UserManager

# Create your models here.

class User(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    identification_type = models.CharField(max_length=255, verbose_name='Identification Type', choices=[('CC', 'Cédula de ciudadanía'), ('CE', 'Cédula de extranjería'), ('PP', 'Pasaporte'), ('TI', 'Tarjeta de identidad')])
    identification_number = models.CharField(max_length=255, verbose_name='Identification Number')
    phone = models.CharField(max_length=255, verbose_name='Phone', blank=True, null=True)
    address = models.TextField(verbose_name='Address', blank=True, null=True)
    city = models.CharField(max_length=255, verbose_name='City', blank=True, null=True)
    role = models.CharField(max_length=255, verbose_name='Role', choices=[('superadmin', 'Superadmin'), ('doctor', 'Doctor'), ('nurse', 'Nurse'), ('receptionist', 'Receptionist'), ('patient', 'Patient'), ('auditor', 'Auditor')])
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Updated At')
    
    objects = UserManager()
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name', 'identification_type', 'identification_number', 'role']
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-created_at']
        