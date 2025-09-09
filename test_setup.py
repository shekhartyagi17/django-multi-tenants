#!/usr/bin/env python
"""
Test script to verify Django Multi-Tenant Banking setup
"""
import os
import sys
import django
import requests
from django.core.management import execute_from_command_line

def test_database_connection():
    """Test database connection"""
    print("🔍 Testing database connection...")
    try:
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'banking_project.settings')
        django.setup()
        
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
            if result:
                print("✅ Database connection successful")
                return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

def test_tenant_models():
    """Test tenant models"""
    print("🔍 Testing tenant models...")
    try:
        from customers.models import Client, Domain
        
        # Check if tenants exist
        tenants = Client.objects.all()
        print(f"✅ Found {tenants.count()} tenants:")
        for tenant in tenants:
            print(f"   - {tenant.name} ({tenant.region})")
        
        # Check domains
        domains = Domain.objects.all()
        print(f"✅ Found {domains.count()} domains:")
        for domain in domains:
            print(f"   - {domain.domain} -> {domain.tenant.name}")
        
        return True
    except Exception as e:
        print(f"❌ Tenant models test failed: {e}")
        return False

def test_bank_models():
    """Test bank models for each tenant"""
    print("🔍 Testing bank models...")
    try:
        from customers.models import Client
        from bank.models import Customer, Account
        
        tenants = Client.objects.all()
        if not tenants:
            print("⚠️  No tenants found. Run setup.py first.")
            return False
        
        for tenant in tenants:
            print(f"   Testing tenant: {tenant.name}")
            # Switch to tenant schema
            connection = tenant.get_connection()
            with connection.cursor() as cursor:
                cursor.execute(f"SET search_path TO {tenant.schema_name}, public")
                # Test if we can query bank models
                customers = Customer.objects.all()
                accounts = Account.objects.all()
                print(f"     - Customers: {customers.count()}")
                print(f"     - Accounts: {accounts.count()}")
        
        print("✅ Bank models test successful")
        return True
    except Exception as e:
        print(f"❌ Bank models test failed: {e}")
        return False

def test_server_endpoints():
    """Test server endpoints (requires server to be running)"""
    print("🔍 Testing server endpoints...")
    endpoints = [
        "http://up.localhost:8000",
        "http://delhi.localhost:8000", 
        "http://bangalore.localhost:8000"
    ]
    
    for endpoint in endpoints:
        try:
            response = requests.get(endpoint, timeout=5)
            if response.status_code == 200:
                print(f"✅ {endpoint} - OK")
            else:
                print(f"⚠️  {endpoint} - Status {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"❌ {endpoint} - Connection failed: {e}")

def main():
    """Run all tests"""
    print("🧪 Django Multi-Tenant Banking - Setup Test")
    print("=" * 50)
    
    tests = [
        test_database_connection,
        test_tenant_models,
        test_bank_models,
    ]
    
    passed = 0
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"📊 Test Results: {passed}/{len(tests)} tests passed")
    
    if passed == len(tests):
        print("🎉 All tests passed! Your setup is working correctly.")
        print("\nNext steps:")
        print("1. Run: python manage.py runserver")
        print("2. Visit: http://up.localhost:8000")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    
    print("\n🔍 Testing server endpoints (requires server to be running):")
    test_server_endpoints()

if __name__ == '__main__':
    main()
