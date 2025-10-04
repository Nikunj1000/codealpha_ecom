import json
from django.http import JsonResponse, Http404
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from .forms import RegisterForm
from .models import Product, Order, OrderItem, StoreUser


def _current_user(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return None
    try:
        return StoreUser.objects.get(id=user_id)
    except StoreUser.DoesNotExist:
        request.session.pop('user_id', None)
        return None


def index(request):
    products = Product.objects.order_by('-created_at')
    return render(request, 'store/index.html', {'products': products})


def product_detail(request, pk):
    product = Product.objects(id=pk).first()
    if not product:
        raise Http404('Product not found')
    return render(request, 'store/detail.html', {'product': product})


def register_view(request):
    form = RegisterForm(request.POST or None)
    error = None
    if request.method == 'POST' and form.is_valid():
        if StoreUser.objects(username=form.cleaned_data['username']).first():
            error = 'Username already taken'
        else:
            user = StoreUser(
                username=form.cleaned_data['username'],
                email=form.cleaned_data.get('email')
            )
            user.set_password(form.cleaned_data['password'])
            user.save()
            request.session['user_id'] = str(user.id)
            return redirect('index')
    return render(request, 'store/register.html', {'form': form, 'error': error})


def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = StoreUser.objects(username=username).first()
        if user and user.check_password(password):
            request.session['user_id'] = str(user.id)
            return redirect('index')
        error = 'Invalid credentials'
    return render(request, 'store/login.html', {'error': error})


def logout_view(request):
    request.session.pop('user_id', None)
    return redirect('index')


@csrf_exempt
def create_order(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'}, status=405)
    data = json.loads(request.body.decode())
    items = data.get('items', [])
    order_items = []
    for it in items:
        prod_id = it.get('product')
        try:
            qty = int(it.get('quantity', 1))
        except (TypeError, ValueError):
            qty = 0
        product = Product.objects(id=prod_id).first()
        if not product or qty < 1:
            continue
        order_items.append(OrderItem(product=product, quantity=qty))
    if not order_items:
        return JsonResponse({'error': 'No valid items'}, status=400)
    user = _current_user(request)
    order = Order(user=user, items=order_items)
    order.save()
    return JsonResponse({'order_id': str(order.id)})


def product_api(request, pk):
    product = Product.objects(id=pk).first()
    if not product:
        raise Http404('Product not found')
    return JsonResponse({
        'id': str(product.id),
        'title': product.title,
        'price': str(product.price_decimal),
    })
