from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST
# Create your views here.
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Order

#endpoint=POST/orders/
@login_required
def create_order(request):
    if request.method == "POST":
        order = Order.objects.create(
            user=reuest.user,
            status="pending"
        )

        return JsonResponse({
            "id": order.id,
            "status": order.status,
            "message": "Order was created"
        })

#endpoint = GET /orders/
@login_required
def list_orders(request):
    orders = Order.objects.filter(user=request.user)

    data = []
    for order in orders:
        data.append({
            "id": order.id,
            "status": order.status,
            "total_price": order.total_price
        })
    
    return  JsonResponse({"orders": data})

#endpoint /orders/<id>/
@login_required
def get_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    items = order.items.all()

    return JsonResponse({
        "id":order.id,
        "status": order.status,
        "items": [
            {
                "product": items.product.name,
                "quantity": item.quantity,
                "price": item.price_at_order_time
            }
            for item in items
        ]
    })

#endpoint = POST /orders/<id>/cancel/
@login_required
@require_POST
def cancel_order(request,order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    if order.status != "pending":
        return JsonResponse({
            "error": "Only pending orders can be cancelled"
        }, status=400)
    order.status = "cancelled"
    order.save()

    return JsonResponse({
        "message": "Order cancelled"
    })