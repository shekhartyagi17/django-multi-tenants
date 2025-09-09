#!/usr/bin/env python
"""
Setup script for Django Multi-Tenant Banking Project
"""
import os
import sys
import django
from django.core.management import execute_from_command_line

def setup_project():
    """Setup the Django project with initial data"""
    
    # Set Django settings
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'banking_project.settings')
    django.setup()
    
    from customers.models import Client, Domain
    
    print("🏦 Setting up Django Multi-Tenant Banking Project...")
    
    # Create tenants (regions)
    tenants_data = [
        {
            'schema_name': 'up',
            'name': 'Uttar Pradesh Branch',
            'region': 'UP',
            'domain': 'up.localhost'
        },
        {
            'schema_name': 'delhi',
            'name': 'Delhi Branch', 
            'region': 'Delhi',
            'domain': 'delhi.localhost'
        },
        {
            'schema_name': 'bangalore',
            'name': 'Bangalore Branch',
            'region': 'Bangalore',
            'domain': 'bangalore.localhost'
        }
    ]
    
    for tenant_data in tenants_data:
        # Create or get tenant
        tenant, created = Client.objects.get_or_create(
            schema_name=tenant_data['schema_name'],
            defaults={
                'name': tenant_data['name'],
                'region': tenant_data['region']
            }
        )
        
        if created:
            print(f"✅ Created tenant: {tenant.name}")
        else:
            print(f"ℹ️  Tenant already exists: {tenant.name}")
        
        # Create or get domain
        domain, created = Domain.objects.get_or_create(
            domain=tenant_data['domain'],
            defaults={
                'tenant': tenant,
                'is_primary': True
            }
        )
        
        if created:
            print(f"✅ Created domain: {domain.domain}")
        else:
            print(f"ℹ️  Domain already exists: {domain.domain}")
    
    print("\n🎉 Setup complete!")
    print("\nNext steps:")
    print("1. Add these entries to your /etc/hosts file:")
    print("   127.0.0.1 up.localhost")
    print("   127.0.0.1 delhi.localhost") 
    print("   127.0.0.1 bangalore.localhost")
    print("\n2. Run migrations:")
    print("   python manage.py migrate_schemas --shared")
    print("   python manage.py migrate_schemas --tenant")
    print("\n3. Start the server:")
    print("   python manage.py runserver")
    print("\n4. Visit:")
    print("   http://up.localhost:8000")
    print("   http://delhi.localhost:8000")
    print("   http://bangalore.localhost:8000")

if __name__ == '__main__':
    setup_project()
