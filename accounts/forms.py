from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model
from .models import Profile
import pytz

User = get_user_model()

# Create comprehensive timezone choices for the form
TIMEZONE_CHOICES = [
    # UTC
    ('UTC', 'UTC'),
    
    # Africa
    ('Africa/Cairo', 'Cairo'),
    ('Africa/Casablanca', 'Casablanca'),
    ('Africa/Johannesburg', 'Johannesburg'),
    ('Africa/Lagos', 'Lagos'),
    ('Africa/Nairobi', 'Nairobi'),
    
    # America - North
    ('America/New_York', 'New York'),
    ('America/Chicago', 'Chicago'),
    ('America/Denver', 'Denver'),
    ('America/Los_Angeles', 'Los Angeles'),
    ('America/Phoenix', 'Phoenix'),
    ('America/Anchorage', 'Anchorage'),
    ('America/Toronto', 'Toronto'),
    ('America/Vancouver', 'Vancouver'),
    ('America/Montreal', 'Montreal'),
    ('America/Mexico_City', 'Mexico City'),
    ('America/Tijuana', 'Tijuana'),
    
    # America - Central
    ('America/Guatemala', 'Guatemala City'),
    ('America/Managua', 'Managua'),
    ('America/Costa_Rica', 'San José'),
    ('America/Panama', 'Panama City'),
    ('America/Havana', 'Havana'),
    ('America/Jamaica', 'Kingston'),
    
    # America - South
    ('America/Sao_Paulo', 'São Paulo'),
    ('America/Argentina/Buenos_Aires', 'Buenos Aires'),
    ('America/Santiago', 'Santiago'),
    ('America/Bogota', 'Bogotá'),
    ('America/Caracas', 'Caracas'),
    ('America/Lima', 'Lima'),
    ('America/La_Paz', 'La Paz'),
    ('America/Montevideo', 'Montevideo'),
    ('America/Asuncion', 'Asunción'),
    
    # Asia - West
    ('Asia/Istanbul', 'Istanbul'),
    ('Asia/Tehran', 'Tehran'),
    ('Asia/Baghdad', 'Baghdad'),
    ('Asia/Kuwait', 'Kuwait City'),
    ('Asia/Riyadh', 'Riyadh'),
    ('Asia/Dubai', 'Dubai'),
    ('Asia/Muscat', 'Muscat'),
    ('Asia/Qatar', 'Doha'),
    ('Asia/Bahrain', 'Manama'),
    ('Asia/Jerusalem', 'Jerusalem'),
    ('Asia/Damascus', 'Damascus'),
    ('Asia/Beirut', 'Beirut'),
    ('Asia/Amman', 'Amman'),
    ('Asia/Nicosia', 'Nicosia'),
    ('Asia/Tbilisi', 'Tbilisi'),
    ('Asia/Yerevan', 'Yerevan'),
    ('Asia/Baku', 'Baku'),
    
    # Asia - Central
    ('Asia/Kabul', 'Kabul'),
    ('Asia/Karachi', 'Karachi'),
    ('Asia/Islamabad', 'Islamabad'),
    ('Asia/Kolkata', 'Mumbai/Delhi/Kolkata'),
    ('Asia/Kathmandu', 'Kathmandu'),
    ('Asia/Dhaka', 'Dhaka'),
    ('Asia/Colombo', 'Colombo'),
    ('Asia/Maldives', 'Maldives'),
    ('Asia/Tashkent', 'Tashkent'),
    ('Asia/Almaty', 'Almaty'),
    ('Asia/Bishkek', 'Bishkek'),
    ('Asia/Dushanbe', 'Dushanbe'),
    ('Asia/Ashgabat', 'Ashgabat'),
    
    # Asia - East
    ('Asia/Shanghai', 'Beijing/Shanghai'),
    ('Asia/Hong_Kong', 'Hong Kong'),
    ('Asia/Taipei', 'Taipei'),
    ('Asia/Tokyo', 'Tokyo'),
    ('Asia/Seoul', 'Seoul'),
    ('Asia/Pyongyang', 'Pyongyang'),
    ('Asia/Manila', 'Manila'),
    ('Asia/Singapore', 'Singapore'),
    ('Asia/Bangkok', 'Bangkok'),
    ('Asia/Ho_Chi_Minh', 'Ho Chi Minh City'),
    ('Asia/Jakarta', 'Jakarta'),
    ('Asia/Kuala_Lumpur', 'Kuala Lumpur'),
    ('Asia/Yangon', 'Yangon'),
    ('Asia/Phnom_Penh', 'Phnom Penh'),
    ('Asia/Vientiane', 'Vientiane'),
    ('Asia/Brunei', 'Brunei'),
    
    # Asia - North
    ('Asia/Yekaterinburg', 'Yekaterinburg'),
    ('Asia/Omsk', 'Omsk'),
    ('Asia/Novosibirsk', 'Novosibirsk'),
    ('Asia/Krasnoyarsk', 'Krasnoyarsk'),
    ('Asia/Irkutsk', 'Irkutsk'),
    ('Asia/Yakutsk', 'Yakutsk'),
    ('Asia/Vladivostok', 'Vladivostok'),
    ('Asia/Magadan', 'Magadan'),
    ('Asia/Kamchatka', 'Kamchatka'),
    
    # Europe - West
    ('Europe/London', 'London'),
    ('Europe/Dublin', 'Dublin'),
    ('Europe/Lisbon', 'Lisbon'),
    ('Europe/Madrid', 'Madrid'),
    ('Europe/Paris', 'Paris'),
    ('Europe/Brussels', 'Brussels'),
    ('Europe/Amsterdam', 'Amsterdam'),
    ('Europe/Luxembourg', 'Luxembourg'),
    ('Europe/Zurich', 'Zurich'),
    ('Europe/Vienna', 'Vienna'),
    ('Europe/Berlin', 'Berlin'),
    ('Europe/Prague', 'Prague'),
    ('Europe/Budapest', 'Budapest'),
    ('Europe/Warsaw', 'Warsaw'),
    ('Europe/Stockholm', 'Stockholm'),
    ('Europe/Oslo', 'Oslo'),
    ('Europe/Copenhagen', 'Copenhagen'),
    ('Europe/Helsinki', 'Helsinki'),
    ('Europe/Tallinn', 'Tallinn'),
    ('Europe/Riga', 'Riga'),
    ('Europe/Vilnius', 'Vilnius'),
    
    # Europe - South
    ('Europe/Rome', 'Rome'),
    ('Europe/Vatican', 'Vatican City'),
    ('Europe/Malta', 'Malta'),
    ('Europe/Athens', 'Athens'),
    ('Europe/Sofia', 'Sofia'),
    ('Europe/Bucharest', 'Bucharest'),
    ('Europe/Belgrade', 'Belgrade'),
    ('Europe/Zagreb', 'Zagreb'),
    ('Europe/Ljubljana', 'Ljubljana'),
    ('Europe/Sarajevo', 'Sarajevo'),
    ('Europe/Podgorica', 'Podgorica'),
    ('Europe/Skopje', 'Skopje'),
    ('Europe/Tirane', 'Tirana'),
    
    # Europe - East
    ('Europe/Moscow', 'Moscow'),
    ('Europe/Kiev', 'Kiev'),
    ('Europe/Minsk', 'Minsk'),
    ('Europe/Chisinau', 'Chisinau'),
    
    # Oceania
    ('Australia/Sydney', 'Sydney'),
    ('Australia/Melbourne', 'Melbourne'),
    ('Australia/Brisbane', 'Brisbane'),
    ('Australia/Perth', 'Perth'),
    ('Australia/Adelaide', 'Adelaide'),
    ('Australia/Darwin', 'Darwin'),
    ('Australia/Hobart', 'Hobart'),
    ('Pacific/Auckland', 'Auckland'),
    ('Pacific/Wellington', 'Wellington'),
    ('Pacific/Fiji', 'Fiji'),
    ('Pacific/Honolulu', 'Honolulu'),
    ('Pacific/Tahiti', 'Tahiti'),
    ('Pacific/Marquesas', 'Marquesas'),
    ('Pacific/Gambier', 'Gambier'),
    ('Pacific/Easter', 'Easter Island'),
    
    # Atlantic
    ('Atlantic/Azores', 'Azores'),
    ('Atlantic/Canary', 'Canary Islands'),
    ('Atlantic/Cape_Verde', 'Cape Verde'),
    ('Atlantic/Reykjavik', 'Reykjavik'),
    
    # Indian Ocean
    ('Indian/Mauritius', 'Mauritius'),
    ('Indian/Reunion', 'Reunion'),
    ('Indian/Mayotte', 'Mayotte'),
    ('Indian/Comoro', 'Comoro'),
    ('Indian/Antananarivo', 'Antananarivo'),
    
    # US Zones (for compatibility)
    ('US/Eastern', 'US Eastern Time'),
    ('US/Central', 'US Central Time'),
    ('US/Mountain', 'US Mountain Time'),
    ('US/Pacific', 'US Pacific Time'),
    ('US/Alaska', 'US Alaska Time'),
    ('US/Hawaii', 'US Hawaii Time'),
]


class CustomUserCreationForm(UserCreationForm):
    """
    Custom user registration form that uses email instead of username.
    """

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email address'
        })
    )

    first_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your first name'
        })
    )

    last_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your last name'
        })
    )

    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter password'
        })
    )

    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm password'
        })
    )

    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'password1', 'password2')

    def save(self, commit=True):
        """Save the user with the provided email and name."""
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']

        if commit:
            user.save()
        return user


class CustomAuthenticationForm(AuthenticationForm):
    """
    Custom login form that uses email instead of username.
    """

    username = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email address',
            'autofocus': True
        })
    )

    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your password'
        })
    )


class ProfileUpdateForm(forms.ModelForm):
    """
    Form for updating user profile information.
    """
    
    timezone = forms.ChoiceField(
        choices=TIMEZONE_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-select'
        }),
        help_text='Select your timezone'
    )

    class Meta:
        model = Profile
        fields = ['bio', 'phone_number', 'timezone', 'email_notifications']
        widgets = {
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Tell us about yourself...'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your phone number'
            }),
            'email_notifications': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }


class UserUpdateForm(forms.ModelForm):
    """
    Form for updating basic user information.
    """

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your first name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your last name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email address'
            })
        }
