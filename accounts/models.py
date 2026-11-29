from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from accounts.identities import normalize_email, normalize_phone
from .managers import CustomUserManager

class User(AbstractUser):
    username = None
    
    class Role(models.TextChoices):
        ADMIN = 'admin', 'Admin'
        STAFF = 'staff', 'Staff'
        CUSTOMER = 'customer', "Customer"
    
    email = models.EmailField(
        unique= True,
        null= True,
        blank= True,
    )
    
    phone = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True
    )
    
    email_verified = models.BooleanField(default=False)
    phone_verified = models.BooleanField(default=False)
    
    role = models.CharField(
        max_length=10,
        choices= Role.choices,
        default= Role.CUSTOMER,
    )
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = [
        
    ]
    
    objects = CustomUserManager()
    
    class Meta(AbstractUser.Meta):
        abstract = False
        base_manager_name = 'objects'
        constraints = [
            models.CheckConstraint(
                condition= (models.Q(email__isnull = False) & ~models.Q(email=''))|
                (models.Q(phone__isnull = False) & ~models.Q(phone='')),
                
                name = 'accounts_user_identity_required', 
            )
        ]
    
    def clean(self):
        super().clean()
        self.email = normalize_email(self.email)
        self.phone = normalize_phone(self.phone)
        self.validate_identity(self.email, self.phone)
    
    def validate_identity(self,email, phone):
        if not email and not phone:
            raise ValidationError("An email address or phone number")
    
    def __str__(self):
     return self.email or self.phone or f"User {self.pk}"