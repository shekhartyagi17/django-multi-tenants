#!/bin/bash

# Setup script for adding required hosts entries
echo "🌐 Setting up hosts file entries for Django Multi-Tenant Banking..."

# Check if running on macOS/Linux
if [[ "$OSTYPE" == "darwin"* ]] || [[ "$OSTYPE" == "linux-gnu"* ]]; then
    HOSTS_FILE="/etc/hosts"
    
    # Check if entries already exist
    if grep -q "up.localhost" "$HOSTS_FILE"; then
        echo "ℹ️  Host entries already exist in $HOSTS_FILE"
    else
        echo "📝 Adding host entries to $HOSTS_FILE"
        echo "" >> "$HOSTS_FILE"
        echo "# Django Multi-Tenant Banking Project" >> "$HOSTS_FILE"
        echo "127.0.0.1 up.localhost" >> "$HOSTS_FILE"
        echo "127.0.0.1 delhi.localhost" >> "$HOSTS_FILE"
        echo "127.0.0.1 bangalore.localhost" >> "$HOSTS_FILE"
        echo "✅ Host entries added successfully!"
    fi
else
    echo "⚠️  This script is for macOS/Linux. For Windows, manually add these entries to C:\\Windows\\System32\\drivers\\etc\\hosts:"
    echo "127.0.0.1 up.localhost"
    echo "127.0.0.1 delhi.localhost"
    echo "127.0.0.1 bangalore.localhost"
fi

echo ""
echo "🎉 Setup complete! You can now run:"
echo "   python manage.py runserver"
echo ""
echo "And visit:"
echo "   http://up.localhost:8000"
echo "   http://delhi.localhost:8000"
echo "   http://bangalore.localhost:8000"
