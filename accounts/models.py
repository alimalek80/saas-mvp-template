from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver


class CustomUserManager(BaseUserManager):
    """
    Custom user manager that uses email as the unique identifier
    instead of username for authentication.
    """

    def create_user(self, email, password=None, **extra_fields):
        """
        Create and save a regular User with the given email and password.
        """
        if not email:
            raise ValueError('The Email field must be set')

        # Normalize email (lowercase the domain part)
        email = self.normalize_email(email)

        # Create user instance
        user = self.model(email=email, **extra_fields)

        # Hash the password
        user.set_password(password)

        # Save to database
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """
        Create and save a SuperUser with the given email and password.
        """
        # Set default values for superuser
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        # Validate superuser permissions
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, password, **extra_fields)


class CustomUser(AbstractUser):
    """
    Custom user model that uses email as the unique identifier.

    This model extends Django's AbstractUser but removes the username field
    and makes email the primary authentication field.
    """

    # Remove username field
    username = None

    # Email field (will be used for authentication)
    email = models.EmailField(
        unique=True,
        help_text='Required. Enter a valid email address.'
    )

    # Additional fields for user identity
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=30, blank=True)

    # Use email field for authentication
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []  # Email is already required as USERNAME_FIELD

    # Use custom manager
    objects = CustomUserManager()

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        """String representation of the user."""
        return self.email

    def get_full_name(self):
        """Return the first_name plus the last_name, with a space in between."""
        full_name = f'{self.first_name} {self.last_name}'
        return full_name.strip()

    def get_short_name(self):
        """Return the short name for the user."""
        return self.first_name or self.email.split('@')[0]
    

class Profile(models.Model):
    """
    User profile model containing additional user information
    that is separate from authentication data.
    """

    # One-to-one relationship with the custom user model
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    # Profile information
    bio = models.TextField(
        max_length=500,
        blank=True,
        help_text='Brief description about yourself'
    )

    phone_number = models.CharField(
        max_length=20,
        blank=True,
        help_text='Contact phone number'
    )

    timezone = models.CharField(
        max_length=50,
        default='UTC',
        help_text='Timezone for the user (e.g., "America/New_York")'
    )

    # Preferences
    email_notifications = models.BooleanField(
        default=True,
        help_text='Receive email notifications for important updates'
    )

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'

    def __str__(self):
        return f'Profile of {self.user.email}'
    
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Automatically create a Profile instance when a new User is created.
    This signal ensures every user has a profile.
    """
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def save_user_profile(sender, instance, **kwargs):
    """
    Save the user profile whenever the user is saved.
    """
    # Create profile if it doesn't exist (for existing users)
    if not hasattr(instance, 'profile'):
        Profile.objects.create(user=instance)
    else:
        instance.profile.save()