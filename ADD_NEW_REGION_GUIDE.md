# 🏦 Adding New Regions to Django Multi-Tenant Banking Project

This guide shows you how to add new regions (tenants) to your Django multi-tenant banking system.

## 🚀 Method 1: Using the Automated Script (Recommended)

### Step 1: Run the Add Region Script
```bash
cd /Users/shekhartyagi/Projects/quid/POC_tanent/django-tenants-bank
source venv/bin/activate
python add_new_region.py
```

### Step 2: Follow the Interactive Prompts
The script will ask you for:
- **Schema name**: e.g., `mumbai`, `chennai`, `kolkata`
- **Region display name**: e.g., `Mumbai Branch`, `Chennai Branch`
- **Region code**: e.g., `MH`, `TN`, `WB`
- **Domain name**: e.g., `mumbai.localhost`, `chennai.localhost`

### Step 3: Add Domain to Hosts File
```bash
# Add the new domain to /etc/hosts
echo "127.0.0.1 mumbai.localhost" | sudo tee -a /etc/hosts
```

### Step 4: Test Your New Region
```bash
# Visit the new region
curl http://mumbai.localhost:8000/

# Test API endpoints
curl -H "Host: mumbai.localhost" http://localhost:8000/api/customers/
```

---

## 🛠️ Method 2: Manual Process

### Step 1: Create Tenant and Domain
```bash
cd /Users/shekhartyagi/Projects/quid/POC_tanent/django-tenants-bank
source venv/bin/activate
python manage.py shell
```

```python
from customers.models import Client, Domain

# Create new tenant
mumbai = Client(
    schema_name="mumbai",
    name="Mumbai Branch",
    region="MH"
)
mumbai.save()

# Create domain
Domain(
    domain="mumbai.localhost",
    tenant=mumbai,
    is_primary=True
).save()

print("✅ Created Mumbai region successfully!")
```

### Step 2: Run Migrations for New Tenant
```bash
# Exit the shell first (Ctrl+D or exit())
python manage.py migrate_schemas --tenant --schema=mumbai
```

### Step 3: Add Domain to Hosts File
```bash
echo "127.0.0.1 mumbai.localhost" | sudo tee -a /etc/hosts
```

### Step 4: Restart Server (if running)
```bash
# Stop the current server (Ctrl+C) and restart
python manage.py runserver
```

---

## 🌐 Method 3: Using Make Commands

### Step 1: Create Tenant via Shell
```bash
make shell
```

```python
from customers.models import Client, Domain

# Create tenant
new_region = Client(schema_name="mumbai", name="Mumbai Branch", region="MH")
new_region.save()

# Create domain
Domain(domain="mumbai.localhost", tenant=new_region, is_primary=True).save()
```

### Step 2: Run Migrations
```bash
python manage.py migrate_schemas --tenant --schema=mumbai
```

### Step 3: Update Hosts
```bash
echo "127.0.0.1 mumbai.localhost" | sudo tee -a /etc/hosts
```

---

## 🧪 Testing Your New Region

### 1. Web Interface Test
```bash
# Visit the new region's homepage
curl http://mumbai.localhost:8000/
```

### 2. API Tests
```bash
# Get customers (should be empty initially)
curl -H "Host: mumbai.localhost" http://localhost:8000/api/customers/

# Create a new customer
curl -X POST -H "Host: mumbai.localhost" \
     -H "Content-Type: application/json" \
     -d '{"name": "Mumbai Customer"}' \
     http://localhost:8000/api/customers/

# Create an account
curl -X POST -H "Host: mumbai.localhost" \
     -H "Content-Type: application/json" \
     -d '{"customer_id": 1, "account_number": "MUM001", "balance": 10000.00}' \
     http://localhost:8000/api/accounts/

# Get accounts
curl -H "Host: mumbai.localhost" http://localhost:8000/api/accounts/
```

### 3. Admin Panel Test
```bash
# Access admin panel
curl -H "Host: mumbai.localhost" http://localhost:8000/admin/
```

---

## 📋 Complete Example: Adding Mumbai Region

### 1. Run the Script
```bash
python add_new_region.py
```

**Input:**
- Schema name: `mumbai`
- Region display name: `Mumbai Branch`
- Region code: `MH`
- Domain name: `mumbai.localhost`

### 2. Add to Hosts
```bash
echo "127.0.0.1 mumbai.localhost" | sudo tee -a /etc/hosts
```

### 3. Test Everything
```bash
# Test homepage
curl http://mumbai.localhost:8000/

# Test API
curl -H "Host: mumbai.localhost" http://localhost:8000/api/customers/

# Create test data
curl -X POST -H "Host: mumbai.localhost" \
     -H "Content-Type: application/json" \
     -d '{"name": "Rajesh Kumar"}' \
     http://localhost:8000/api/customers/

curl -X POST -H "Host: mumbai.localhost" \
     -H "Content-Type: application/json" \
     -d '{"customer_id": 1, "account_number": "MUM001", "balance": 50000.00}' \
     http://localhost:8000/api/accounts/
```

---

## 🔍 Verifying Multi-Tenancy

### Test Data Isolation
```bash
# Create customer in Mumbai
curl -X POST -H "Host: mumbai.localhost" \
     -H "Content-Type: application/json" \
     -d '{"name": "Mumbai Customer"}' \
     http://localhost:8000/api/customers/

# Create customer in Delhi
curl -X POST -H "Host: delhi.localhost" \
     -H "Content-Type: application/json" \
     -d '{"name": "Delhi Customer"}' \
     http://localhost:8000/api/customers/

# Check Mumbai customers (should only show Mumbai customers)
curl -H "Host: mumbai.localhost" http://localhost:8000/api/customers/

# Check Delhi customers (should only show Delhi customers)
curl -H "Host: delhi.localhost" http://localhost:8000/api/customers/
```

---

## 🚨 Troubleshooting

### Common Issues:

1. **Domain not found error:**
   - Check if domain is added to `/etc/hosts`
   - Restart your browser or clear DNS cache

2. **Migration errors:**
   - Ensure you're in the correct directory
   - Check if virtual environment is activated
   - Verify database connection

3. **Schema already exists:**
   - Check if tenant with same schema_name already exists
   - Use a different schema name

4. **Permission denied for hosts file:**
   - Use `sudo` when editing `/etc/hosts`
   - Check file permissions

### Debug Commands:
```bash
# Check if tenant exists
python manage.py shell -c "from customers.models import Client; print(Client.objects.all())"

# Check domains
python manage.py shell -c "from customers.models import Domain; print(Domain.objects.all())"

# Test database connection
python manage.py dbshell
```

---

## 📊 Available Regions

After adding new regions, you can see all available regions:

```bash
python manage.py shell -c "
from customers.models import Client, Domain
print('Available Regions:')
for client in Client.objects.all():
    domains = Domain.objects.filter(tenant=client)
    print(f'- {client.name} ({client.region}) - {[d.domain for d in domains]}')
"
```

---

## 🎯 Best Practices

1. **Naming Convention:**
   - Schema names: lowercase, no spaces (e.g., `mumbai`, `chennai`)
   - Region codes: 2-3 letter codes (e.g., `MH`, `TN`, `WB`)
   - Domain names: descriptive with `.localhost` (e.g., `mumbai.localhost`)

2. **Testing:**
   - Always test the new region after creation
   - Verify data isolation between regions
   - Test both web interface and API endpoints

3. **Documentation:**
   - Keep track of all regions in your documentation
   - Document any custom configurations per region

4. **Backup:**
   - Backup your database before adding new regions
   - Test in development environment first

---

## 🚀 Quick Reference

### Essential Commands:
```bash
# Add new region (automated)
python add_new_region.py

# Manual tenant creation
python manage.py shell

# Run migrations for new tenant
python manage.py migrate_schemas --tenant --schema=SCHEMA_NAME

# Add domain to hosts
echo "127.0.0.1 DOMAIN_NAME" | sudo tee -a /etc/hosts

# Test new region
curl http://DOMAIN_NAME:8000/
```

### API Testing:
```bash
# Test customers API
curl -H "Host: DOMAIN_NAME" http://localhost:8000/api/customers/

# Test accounts API
curl -H "Host: DOMAIN_NAME" http://localhost:8000/api/accounts/
```

That's it! You now know how to add new regions to your Django multi-tenant banking system. 🎉
