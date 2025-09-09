# Django Multi-Tenant Banking System

A Django-based multi-tenant banking application that demonstrates how to use `django-tenants` to create separate database schemas for different regions/branches.

## 🏗️ Project Structure

```
django-tenants-bank/
├── manage.py
├── requirements.txt
├── setup.py
├── banking_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── customers/      # Tenant app (regions)
│   ├── __init__.py
│   ├── models.py
│   ├── admin.py
│   ├── apps.py
│   └── migrations/
└── bank/           # Tenant-specific app
    ├── __init__.py
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── apps.py
    ├── migrations/
    └── templates/
        └── bank/
            └── home.html
```

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.8+
- PostgreSQL 12+
- Virtual environment (recommended)

### 2. Database Setup

Create a PostgreSQL database:

```sql
CREATE DATABASE bank;
CREATE USER tyagi WITH PASSWORD 'admin@123';
GRANT ALL PRIVILEGES ON DATABASE bank TO tyagi;
```

### 3. Installation

```bash
# Clone and navigate to project
cd django-tenants-bank

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Database Migrations

```bash
# Run shared migrations (for tenant models)
python manage.py migrate_schemas --shared

# Run tenant migrations (for bank app)
python manage.py migrate_schemas --tenant
```

### 5. Create Tenants

```bash
# Run the setup script
python setup.py
```

Or manually create tenants:

```bash
python manage.py shell
```

```python
from customers.models import Client, Domain

# Create UP branch
up = Client(schema_name="up", name="Uttar Pradesh Branch", region="UP")
up.save()
Domain(domain="up.localhost", tenant=up, is_primary=True).save()

# Create Delhi branch
delhi = Client(schema_name="delhi", name="Delhi Branch", region="Delhi")
delhi.save()
Domain(domain="delhi.localhost", tenant=delhi, is_primary=True).save()

# Create Bangalore branch
bangalore = Client(schema_name="bangalore", name="Bangalore Branch", region="Bangalore")
bangalore.save()
Domain(domain="bangalore.localhost", tenant=bangalore, is_primary=True).save()
```

### 6. Configure Hosts

Add these entries to your `/etc/hosts` file:

```
127.0.0.1 up.localhost
127.0.0.1 delhi.localhost
127.0.0.1 bangalore.localhost
```

### 7. Run Server

```bash
python manage.py runserver
```

### 8. Access the Application

Visit these URLs in your browser:

- **UP Branch**: http://up.localhost:8000
- **Delhi Branch**: http://delhi.localhost:8000
- **Bangalore Branch**: http://bangalore.localhost:8000
- **Admin Panel**: http://up.localhost:8000/admin/

## 🏦 Features

### Multi-Tenant Architecture
- Each region/branch has its own database schema
- Shared tenant management in the `customers` app
- Tenant-specific banking data in the `bank` app

### Models

#### Tenant Models (Shared)
- **Client**: Represents a bank branch/region
- **Domain**: Maps domains to tenants

#### Banking Models (Tenant-specific)
- **Customer**: Bank customers
- **Account**: Customer bank accounts

### API Endpoints

Each tenant has its own API endpoints:

- `GET /api/customers/` - List all customers
- `POST /api/customers/` - Create a new customer
- `GET /api/accounts/` - List all accounts  
- `POST /api/accounts/` - Create a new account

### Admin Interface

Access the Django admin at `/admin/` for each tenant to manage:
- Tenants and domains
- Customers and accounts
- All banking data

## 🔧 Configuration

### Database Settings

The project is configured to use PostgreSQL with the following settings:

```python
DATABASES = {
    "default": {
        "ENGINE": "django_tenants.postgresql_backend",
        "NAME": "bank",
        "USER": "tyagi", 
        "PASSWORD": "admin@123",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

### Tenant Configuration

```python
TENANT_MODEL = "customers.Client"
TENANT_DOMAIN_MODEL = "customers.Domain"
```

## 📝 Adding New Regions

To add a new region (e.g., Mumbai):

```python
from customers.models import Client, Domain

# Create new tenant
mumbai = Client(schema_name="mumbai", name="Mumbai Branch", region="Mumbai")
mumbai.save()

# Create domain
Domain(domain="mumbai.localhost", tenant=mumbai, is_primary=True).save()
```

Then add `127.0.0.1 mumbai.localhost` to your `/etc/hosts` file.

## 🧪 Testing

Test the multi-tenant functionality:

1. Visit different tenant URLs
2. Add customers/accounts in one tenant
3. Verify data isolation between tenants
4. Test API endpoints for each tenant

## 📚 Key Concepts

### Schema Isolation
- Each tenant gets its own PostgreSQL schema
- Data is completely isolated between tenants
- Shared apps run on the public schema
- Tenant apps run on individual tenant schemas

### Domain Resolution
- `django-tenants` automatically routes requests based on domain
- Each tenant can have multiple domains
- Primary domain is used for tenant identification

### Middleware
- `TenantMainMiddleware` handles tenant resolution
- Must be first in the middleware stack
- Automatically sets the database schema for each request

## 🛠️ Development

### Running Migrations

```bash
# For shared apps
python manage.py migrate_schemas --shared

# For tenant apps  
python manage.py migrate_schemas --tenant

# For specific tenant
python manage.py migrate_schemas --tenant --schema=up
```

### Creating Superuser

```bash
# For public schema (tenant management)
python manage.py createsuperuser

# For specific tenant
python manage.py createsuperuser --schema=up
```

## 📦 Dependencies

- Django >= 5.0
- psycopg2-binary >= 2.9
- django-tenants >= 3.6.1

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is for educational purposes. Feel free to use and modify as needed.

## 🆘 Troubleshooting

### Common Issues

1. **Database connection errors**: Verify PostgreSQL is running and credentials are correct
2. **Domain not found**: Check `/etc/hosts` file and ensure domains are added
3. **Migration errors**: Run migrations in the correct order (shared first, then tenant)
4. **Template not found**: Ensure `TEMPLATES` setting includes `APP_DIRS = True`

### Getting Help

- Check Django Tenants documentation: https://django-tenants.readthedocs.io/
- Django documentation: https://docs.djangoproject.com/
- PostgreSQL documentation: https://www.postgresql.org/docs/
