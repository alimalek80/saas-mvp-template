# Django SaaS MVP Template 🚀

A comprehensive Django-based Software as a Service (SaaS) MVP template designed to accelerate the development of modern web applications. This template provides a solid foundation with essential SaaS features, clean architecture, and production-ready configurations.

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Configuration](#configuration)
- [Development](#development)
- [Apps Overview](#apps-overview)
- [API Documentation](#api-documentation)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **Multi-tenant Architecture** - Support for workspaces and projects
- **User Management** - Complete authentication and authorization system
- **Billing & Subscriptions** - Ready-to-implement payment processing
- **RESTful API** - Django REST Framework integration
- **Admin Dashboard** - Comprehensive management interface
- **Database Support** - PostgreSQL with environment-based configuration
- **Security First** - Environment variables for sensitive data
- **Scalable Structure** - Modular app architecture
- **Development Ready** - Pre-configured development environment

## 🏗️ Project Structure

```
saas_mvp_template/
├── accounts/           # User management and authentication
├── api/               # REST API endpoints and serializers
├── billing/           # Payment processing and subscription management
├── core/              # Core functionality and utilities
├── dashboard/         # Admin and user dashboard
├── projects/          # Project management functionality
├── workspaces/        # Multi-tenant workspace management
├── saas_mvp_template/ # Main project configuration
├── manage.py          # Django management script
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variables template
└── README.md          # This file
```

## 🚀 Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/alimalek80/saas-mvp-template.git
   cd saas_mvp_template
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Set up database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

## 📦 Installation

### Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)

### System Dependencies

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install python3-pip python3-venv postgresql postgresql-contrib libpq-dev
```

**macOS:**
```bash
brew install python postgresql
```

**Windows:**
- Install Python from [python.org](https://python.org)
- Install PostgreSQL from [postgresql.org](https://postgresql.org)

### Python Dependencies

Install all required packages:
```bash
pip install -r requirements.txt
```

### Key Dependencies

- **Django 6.0.2** - Web framework
- **Django REST Framework** - API development
- **psycopg2-binary** - PostgreSQL adapter
- **python-decouple** - Environment variable management

## ⚙️ Configuration

### Environment Variables

Copy the example environment file and configure your settings:

```bash
cp .env.example .env
```

Update the following variables in your `.env` file:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True

# Database Configuration
DB_ENGINE=django.db.backends.postgresql
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

### Database Setup

1. **Create PostgreSQL database**
   ```sql
   createdb your_database_name
   createuser your_database_user
   ```

2. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

## 🔧 Development

### Running the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

### Creating Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Running Tests

```bash
python manage.py test
```

### Static Files

```bash
python manage.py collectstatic
```

## 📁 Apps Overview

### 🔐 Accounts
User authentication, registration, and profile management.

**Features:**
- User registration and login
- Profile management
- Password reset functionality
- Email verification

### 🔌 API
RESTful API endpoints using Django REST Framework.

**Features:**
- Token-based authentication
- Serialized data responses
- API versioning support
- Comprehensive error handling

### 💳 Billing
Payment processing and subscription management.

**Features:**
- Subscription plans
- Payment processing integration
- Billing history
- Invoice generation

### 🎯 Core
Core functionality and shared utilities.

**Features:**
- Base models and mixins
- Common utilities
- Shared templates
- Configuration helpers

### 📊 Dashboard
Administrative and user dashboard interfaces.

**Features:**
- User analytics
- System monitoring
- Management interfaces
- Data visualization

### 📋 Projects
Project management and organization.

**Features:**
- Project creation and management
- Team collaboration
- Resource allocation
- Progress tracking

### 🏢 Workspaces
Multi-tenant workspace functionality.

**Features:**
- Multi-tenant architecture
- Workspace isolation
- Team management
- Access control

## 📚 API Documentation

The API is built using Django REST Framework and follows RESTful conventions.

### Authentication

```bash
# Obtain token
POST /api/auth/token/
{
    "username": "your_username",
    "password": "your_password"
}

# Use token in requests
Authorization: Token your_token_here
```

### Endpoints

- `GET /api/accounts/` - User accounts
- `GET /api/workspaces/` - Workspaces
- `GET /api/projects/` - Projects
- `GET /api/billing/` - Billing information

## 🚀 Deployment

### Environment Setup

1. **Set production environment variables**
   ```env
   DEBUG=False
   SECRET_KEY=production-secret-key
   ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
   ```

2. **Configure database for production**
   ```env
   DB_HOST=your-production-db-host
   DB_NAME=your-production-db-name
   DB_USER=your-production-db-user
   DB_PASSWORD=your-production-db-password
   ```

### Static Files

```bash
python manage.py collectstatic --noinput
```

### Migration

```bash
python manage.py migrate --noinput
```

### Deployment Platforms

This template is compatible with:
- Heroku
- AWS (EC2, Elastic Beanstalk)
- DigitalOcean
- Google Cloud Platform
- Railway
- Render

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 coding style
- Write comprehensive tests
- Update documentation
- Use meaningful commit messages

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Links

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

## 🆘 Support

If you encounter any issues or have questions, please:

1. Check the [Issues](https://github.com/yourusername/saas-mvp-template/issues) page
2. Create a new issue with detailed information
3. Contact the maintainers

---

**Built with ❤️ using Django**

*This template provides a solid foundation for building modern SaaS applications. Customize it according to your specific requirements and scale as needed.*
