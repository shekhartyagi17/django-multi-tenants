# Django Multi-Tenant Banking Project Makefile

.PHONY: help install migrate setup run test clean

help: ## Show this help message
	@echo "Django Multi-Tenant Banking Project"
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies
	pip install -r requirements.txt

migrate: ## Run database migrations
	python manage.py migrate_schemas --shared
	python manage.py migrate_schemas --tenant

setup: ## Setup tenants and domains
	python setup.py

run: ## Start development server
	python manage.py runserver

test: ## Run setup tests
	python test_setup.py

clean: ## Clean up Python cache files
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

superuser: ## Create superuser for public schema
	python manage.py createsuperuser

superuser-tenant: ## Create superuser for specific tenant (usage: make superuser-tenant SCHEMA=up)
	python manage.py createsuperuser --schema=$(SCHEMA)

shell: ## Open Django shell
	python manage.py shell

shell-tenant: ## Open Django shell for specific tenant (usage: make shell-tenant SCHEMA=up)
	python manage.py shell --schema=$(SCHEMA)

# Full setup from scratch
full-setup: install migrate setup ## Complete setup from scratch
	@echo "🎉 Full setup complete!"
	@echo "Run 'make run' to start the server"
