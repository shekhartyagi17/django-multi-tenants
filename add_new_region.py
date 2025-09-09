#!/usr/bin/env python
"""
Script to add a new region to the Django Multi-Tenant Banking Project
Usage: python add_new_region.py
"""
import os
import sys
import django
from django.core.management import execute_from_command_line

def add_new_region():
    """Add a new region to the banking system"""
    
    # Set Django settings
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'banking_project.settings')
    django.setup()
    
    from customers.models import Client, Domain
    
    print("🏦 Adding New Region to Django Multi-Tenant Banking Project")
    print("=" * 60)
    
    # Get region details from user
    print("\nEnter the details for the new region:")
    schema_name = input("Schema name (e.g., mumbai, chennai, kolkata): ").strip().lower()
    region_name = input("Region display name (e.g., Mumbai Branch, Chennai Branch): ").strip()
    region_code = input("Region code (e.g., MH, TN, WB): ").strip().upper()
    domain_name = input("Domain name (e.g., mumbai.localhost, chennai.localhost): ").strip()
    
    if not all([schema_name, region_name, region_code, domain_name]):
        print("❌ All fields are required!")
        return
    
    try:
        # Create new tenant
        print(f"\n🔄 Creating tenant: {region_name}")
        tenant = Client(
            schema_name=schema_name,
            name=region_name,
            region=region_code
        )
        tenant.save()
        print(f"✅ Created tenant: {tenant.name}")
        
        # Create domain
        print(f"🔄 Creating domain: {domain_name}")
        domain = Domain(
            domain=domain_name,
            tenant=tenant,
            is_primary=True
        )
        domain.save()
        print(f"✅ Created domain: {domain.domain}")
        
        # Run migrations for the new tenant
        print(f"🔄 Running migrations for {schema_name} schema...")
        from django.core.management import call_command
        call_command('migrate_schemas', '--tenant', '--schema', schema_name)
        print(f"✅ Migrations completed for {schema_name}")
        
        print(f"\n🎉 Successfully added new region: {region_name}")
        print(f"\nNext steps:")
        print(f"1. Add this entry to your /etc/hosts file:")
        print(f"   127.0.0.1 {domain_name}")
        print(f"\n2. Restart your Django server if it's running")
        print(f"\n3. Visit your new region:")
        print(f"   http://{domain_name}:8000")
        print(f"\n4. Test the API:")
        print(f"   curl -H 'Host: {domain_name}' http://localhost:8000/api/customers/")
        
    except Exception as e:
        print(f"❌ Error creating region: {e}")
        return

if __name__ == '__main__':
    add_new_region()
