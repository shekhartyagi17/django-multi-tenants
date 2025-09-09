from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from .models import Customer, Account
import json


def home(request):
    """Home page showing tenant information"""
    tenant = request.tenant
    customers = Customer.objects.all()
    accounts = Account.objects.all()
    
    context = {
        'tenant': tenant,
        'customers': customers,
        'accounts': accounts,
    }
    return render(request, 'bank/home.html', context)


@method_decorator(csrf_exempt, name='dispatch')
class CustomerAPIView(View):
    def get(self, request):
        """Get all customers"""
        customers = Customer.objects.all()
        data = [{'id': c.id, 'name': c.name, 'age': c.age, 'created_at': c.created_at} for c in customers]
        return JsonResponse({'customers': data})
    
    def post(self, request):
        """Create a new customer"""
        try:
            data = json.loads(request.body)
            customer = Customer.objects.create(
                name=data['name'],
                age=data.get('age')
            )
            return JsonResponse({'id': customer.id, 'name': customer.name, 'age': customer.age}, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)


@method_decorator(csrf_exempt, name='dispatch')
class AccountAPIView(View):
    def get(self, request):
        """Get all accounts"""
        accounts = Account.objects.select_related('customer').all()
        data = [{
            'id': a.id, 
            'customer_name': a.customer.name,
            'account_number': a.account_number,
            'balance': float(a.balance)
        } for a in accounts]
        return JsonResponse({'accounts': data})
    
    def post(self, request):
        """Create a new account"""
        try:
            data = json.loads(request.body)
            customer = Customer.objects.get(id=data['customer_id'])
            account = Account.objects.create(
                customer=customer,
                account_number=data['account_number'],
                balance=data.get('balance', 0)
            )
            return JsonResponse({
                'id': account.id,
                'customer_name': account.customer.name,
                'account_number': account.account_number,
                'balance': float(account.balance)
            }, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
