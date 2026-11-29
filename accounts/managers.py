from django.contrib.auth.models import UserManager

class CustomUserManager(UserManager):
    def create_user(self, email = None, password = None, **extra_fields):
        print("create_user() called")

        # phone = extra_fields.get('phone')
        
        # extra_fields['phone'] = phone
        
        
        if not email and not extra_fields['phone']:
            raise ValueError("email or phone is required")
        
    
        
        user = self.model(
            email=email,
            **extra_fields
        )
        
        if password is not None:
            user.set_password(password)
        else:
            user.set_unusable_password()
        
     
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password, **extra_fields):
        print("create_superuser() called")
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("role", "admin")
        return self.create_user( email =email, password = password, **extra_fields)