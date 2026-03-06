# Django SaaS MVP Template - Architecture Documentation

## Overview

This Django SaaS MVP Template is a comprehensive starter project designed to accelerate the development of Software as a Service (SaaS) applications. Built with Django, PostgreSQL, and Bootstrap, it provides a solid foundation for creating scalable, production-ready SaaS products.

## Tech Stack

- **Backend**: Django 6.0.2
- **Database**: PostgreSQL
- **Frontend**: Bootstrap 5.1.3 (CDN)
- **Icons**: Bootstrap Icons
- **Authentication**: Django's built-in auth with custom user model
- **Environment**: python-decouple for environment variables
- **API**: Django REST Framework (configured but not implemented)

## Project Structure

```
saas_mvp_template/
├── manage.py
├── requirements.txt
├── README.md
├── tutorials/                  # Learning materials and guides
├── docs/                       # Documentation
├── saas_mvp_template/         # Main Django project configuration
│   ├── __init__.py
│   ├── settings.py            # Environment-based configuration
│   ├── urls.py                # Main URL routing
│   ├── wsgi.py
│   └── asgi.py
└── [apps]/                    # Django applications (detailed below)
```

## Django Applications

### Core App (`core/`)
**Purpose**: Public-facing pages and shared functionality

- **Responsibility**: Landing page, public content, shared utilities
- **Key Features**: 
  - Home page with feature showcase
  - Redirects authenticated users to dashboard
  - Base template for public layout
  
**Key Files**:
- `views.py`: Home page view with auth-based redirection
- `templates/core/base.html`: Public layout template with navigation
- `templates/core/home.html`: Marketing/landing page

### Accounts App (`accounts/`)
**Purpose**: User authentication and profile management

- **Responsibility**: User registration, login, logout, profile management
- **Key Features**:
  - CustomUser model with email-based authentication
  - User profiles with additional fields
  - Complete auth flow (signup, login, logout)
  - Profile editing functionality

**Key Files**:
- `models.py`: CustomUser and Profile models
- `forms.py`: Authentication and profile forms
- `views.py`: Auth views and profile management
- `templates/accounts/`: Auth-related templates

### Dashboard App (`dashboard/`)
**Purpose**: Main authenticated user interface

- **Responsibility**: Dashboard layout, user overview, navigation hub
- **Key Features**:
  - Sidebar-based dashboard layout
  - User overview and account information
  - Integration with all other modules
  - Mobile-responsive design

**Key Files**:
- `views.py`: Dashboard home view with user context
- `templates/dashboard/base_dashboard.html`: Dashboard layout template
- `templates/dashboard/components/`: Reusable UI components
- `templates/dashboard/home.html`: Main dashboard page

### Workspaces App (`workspaces/`)
**Purpose**: Team collaboration and project organization (Placeholder)

- **Responsibility**: Multi-user workspaces, team management
- **Current Status**: Placeholder with coming soon page
- **Future Features**: Workspace creation, team invites, permission management

### Projects App (`projects/`)
**Purpose**: Project management and tracking (Placeholder)

- **Responsibility**: Project creation, task management, progress tracking
- **Current Status**: Placeholder with coming soon page  
- **Future Features**: Project lifecycle management, task assignment, reporting

### Billing App (`billing/`)
**Purpose**: Subscription and payment management (Placeholder)

- **Responsibility**: Payment processing, subscription management, invoicing
- **Current Status**: Placeholder with coming soon page
- **Future Features**: Stripe integration, subscription plans, billing history

### API App (`api/`)
**Purpose**: RESTful API endpoints (Placeholder)

- **Responsibility**: API key management, rate limiting, documentation
- **Current Status**: Placeholder with coming soon page
- **Future Features**: API key generation, usage monitoring, documentation

## Authentication Architecture

### CustomUser Model
- **Primary Key**: Email address (instead of username)
- **Fields**: email, first_name, last_name, standard Django user fields
- **Authentication**: Email + password
- **Manager**: CustomUserManager for user creation

### Profile Model
- **Relationship**: OneToOne with CustomUser
- **Fields**: phone_number, bio, timezone, email_notifications
- **Auto-creation**: Signal-based profile creation on user registration
- **Purpose**: Extended user information without modifying auth model

### Auth Flow
1. **Registration**: Email-based signup with automatic profile creation
2. **Login**: Email + password authentication
3. **Redirection**: Authenticated users → Dashboard, Public users → Home
4. **Protection**: All dashboard routes require authentication

### Route Protection
- **Public routes**: `/`, `/accounts/login/`, `/accounts/signup/`
- **Protected routes**: `/dashboard/`, `/workspaces/`, `/projects/`, `/billing/`, `/api/`
- **Middleware**: Django's built-in authentication middleware
- **Decorators**: `@login_required` for function-based views, `@method_decorator(login_required)` for class-based views

## Template Architecture

### Two-Layout System

#### Public Layout (`core/base.html`)
- **Purpose**: Marketing pages, landing page, authentication forms
- **Features**: 
  - Marketing navigation with login/signup
  - Footer
  - Bootstrap-based responsive design
  - Message display system

#### Dashboard Layout (`dashboard/base_dashboard.html`)
- **Purpose**: All authenticated user interfaces
- **Features**:
  - Sidebar navigation
  - Header with user dropdown
  - Main content area
  - Mobile-responsive with offcanvas sidebar
  - Message display system

### Component System
- **Sidebar**: `dashboard/components/sidebar.html` - Navigation with user info
- **Header**: `dashboard/components/header.html` - Top bar with user actions
- **Reusable**: Components can be included in any dashboard template

### Template Inheritance
```
base_dashboard.html
├── dashboard/home.html
├── workspaces/home.html
├── projects/home.html
├── billing/home.html
└── api/home.html

core/base.html
├── core/home.html
├── accounts/login.html
├── accounts/signup.html
└── accounts/profile_edit.html
```

## Database Configuration

### PostgreSQL Setup
- **Engine**: `django.db.backends.postgresql`
- **Configuration**: Environment variable based
- **Required Variables**: `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`
- **Development**: Local PostgreSQL instance

### Environment Variables
```bash
SECRET_KEY=your-secret-key
DEBUG=True
DB_ENGINE=django.db.backends.postgresql
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

## Security Features

### Built-in Django Security
- CSRF protection enabled
- XSS protection via template escaping
- Clickjacking protection
- SQL injection prevention via ORM
- Password hashing and validation

### Custom Security Measures
- Email-based authentication (no usernames)
- Environment-based configuration
- Route-based access control
- Secure session management

## Frontend Architecture

### Bootstrap 5 Integration
- **CDN-based**: No local CSS files needed
- **Icons**: Bootstrap Icons CDN
- **Responsive**: Mobile-first design
- **Components**: Cards, forms, navigation, modals

### CSS Strategy
- **Minimal Custom CSS**: Relies heavily on Bootstrap utilities
- **Component-based**: Styling within individual templates
- **Consistent**: Bootstrap design system throughout
- **Maintainable**: CDN-based updates

## URL Routing Structure

```
/                          # Public home page (core app)
/accounts/
    login/                # Login page
    logout/               # Logout page  
    signup/               # Registration page
    profile/edit/         # Profile editing
/dashboard/               # Main dashboard (authenticated)
/workspaces/              # Workspace management (placeholder)
/projects/                # Project management (placeholder)
/billing/                 # Billing management (placeholder)
/api/                     # API management (placeholder)
/admin/                   # Django admin interface
```

## Future Extension Guidelines

### Adding New Features
1. **Create Django App**: `python manage.py startapp feature_name`
2. **Add to INSTALLED_APPS**: Include in settings.py
3. **Create Models**: Define data models if needed
4. **Create Views**: Implement business logic
5. **Create Templates**: Use dashboard layout inheritance
6. **Add URLs**: Create app-specific URLs and include in main config
7. **Update Navigation**: Add links to sidebar component

### Database Migrations
- Always create migrations: `python manage.py makemigrations`
- Apply migrations: `python manage.py migrate`
- Review migration files before applying in production

### Template Extension
- Use `dashboard/base_dashboard.html` for authenticated pages
- Use `core/base.html` for public pages
- Create components in `templates/app_name/components/` for reusability
- Follow Bootstrap design patterns for consistency

### API Development
- Django REST Framework is installed and ready
- Add API views to the `api` app
- Implement authentication (Token, Session, or JWT)
- Add API documentation (consider django-rest-swagger)

## Development Workflow

### Local Development
1. **Environment Setup**: Create `.env` file with required variables
2. **Database**: Ensure PostgreSQL is running
3. **Migrations**: Apply initial migrations
4. **Superuser**: Create admin user for testing
5. **Run Server**: `python manage.py runserver`

### Testing Strategy
- **Unit Tests**: Test models, views, and forms
- **Integration Tests**: Test user flows and auth
- **Template Tests**: Verify template rendering
- **Database Tests**: Test model relationships and constraints

### Deployment Considerations
- **Environment Variables**: Use production values
- **Static Files**: Configure static file serving
- **Database**: Use managed PostgreSQL service
- **Security**: Update security settings for production
- **Monitoring**: Implement logging and monitoring

## Best Practices Implemented

### Django Best Practices
- **App-based Architecture**: Modular, reusable applications
- **Custom User Model**: Implemented from project start
- **Environment Configuration**: Sensitive data in environment variables
- **Template Inheritance**: DRY principle for templates
- **URL Namespacing**: Organized URL patterns

### Code Organization
- **Separation of Concerns**: Each app has clear responsibility
- **Component Reusability**: Template components for UI elements
- **Consistent Naming**: Following Django conventions
- **Documentation**: Inline comments and docstrings

### Security Best Practices
- **No Hardcoded Secrets**: Environment variable configuration
- **Authentication Required**: Protected routes enforcement
- **CSRF Protection**: Enabled by default
- **Input Validation**: Form-based validation

This architecture provides a solid foundation for building SaaS applications while maintaining flexibility for future enhancements and scalability requirements.