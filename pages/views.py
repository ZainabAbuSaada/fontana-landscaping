from django.shortcuts import render, get_object_or_404, redirect
from store.models import Plant

# =====================
# BASIC PAGES
# =====================
def home(request):
    return render(request, 'pages/home.html')

def services(request):
    return render(request, 'pages/services.html')

def projects(request):
    return render(request, 'pages/projects.html')

def contact(request):
    return render(request, 'pages/contact.html')


# =====================
# STORE
# =====================
def store(request):
    plants = Plant.objects.all()
    return render(request, 'pages/store.html', {'plants': plants})


def plant_detail(request, plant_id):
    plant = get_object_or_404(Plant, id=plant_id)
    return render(request, 'pages/plant_detail.html', {'plant': plant})


# =====================
# CART
# =====================
def add_to_cart(request, plant_id):
    plant = get_object_or_404(Plant, id=plant_id)

    cart = request.session.get('cart')
    if not cart or not isinstance(cart, dict):
        cart = {}

    pid = str(plant.id)

    if pid in cart:
        cart[pid]['quantity'] += 1
    else:
        cart[pid] = {
            'name': plant.name,
            'price': float(plant.selling_price),
            'quantity': 1,
            'image': plant.image.url
        }

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')
def increase_quantity(request, plant_id):
    cart = request.session.get('cart', {})
    pid = str(plant_id)

    if pid in cart:
        cart[pid]['quantity'] += 1

    request.session['cart'] = cart
    request.session.modified = True
    return redirect('cart')


def decrease_quantity(request, plant_id):
    cart = request.session.get('cart', {})
    pid = str(plant_id)

    if pid in cart:
        cart[pid]['quantity'] -= 1
        if cart[pid]['quantity'] <= 0:
            del cart[pid]

    request.session['cart'] = cart
    request.session.modified = True
    return redirect('cart')


def cart(request):
    cart = request.session.get('cart', {})
    total_price = sum(
        item['price'] * item['quantity']
        for item in cart.values()
    )

    return render(request, 'pages/cart.html', {
        'cart': cart,
        'total_price': total_price
    })


def remove_from_cart(request, plant_id):
    cart = request.session.get('cart', {})
    pid = str(plant_id)

    if pid in cart:
        del cart[pid]

    request.session['cart'] = cart
    return redirect('cart')


# =====================
# CHECKOUT
# =====================
def checkout(request):
    cart = request.session.get('cart', {})

    items = []
    total = 0

    for plant_id, item in cart.items():
        plant = Plant.objects.get(id=int(plant_id))
        quantity = item['quantity']   # ✅ هون الفرق
        subtotal = plant.selling_price * quantity
        total += subtotal

        items.append({
            'plant': plant,
            'quantity': quantity,
            'subtotal': subtotal
        })

    if request.method == 'POST':
        # لاحقًا ربط الدفع
        request.session['cart'] = {}
        return redirect('home')

    return render(request, 'pages/checkout.html', {
        'items': items,
        'total': total
    })

def checkout_cart(request):
    cart = request.session.get('cart', {})
    plants = []
    total = 0

    for plant_id, qty in cart.items():
        plant = get_object_or_404(Plant, id=plant_id)
        plant.quantity = qty
        plant.subtotal = plant.selling_price * qty
        total += plant.subtotal
        plants.append(plant)

    return render(request, 'pages/checkout.html', {
        'plants': plants,
        'total': total
    })
