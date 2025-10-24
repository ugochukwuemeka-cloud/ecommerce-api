from django.contrib import admin
from django.contrib.auth import get_user_model
from django.template.response import TemplateResponse
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta

from products.models import Product
from orders.models import Order

User = get_user_model()


class CustomAdminSite(admin.AdminSite):
    site_header = "E-Commerce Admin"
    site_title = "E-Commerce Dashboard"
    index_title = "Dashboard"

    def index(self, request, extra_context=None):
        today = timezone.now().date()
        last_7_days = [today - timedelta(days=i) for i in range(6, -1, -1)]

        # Aggregate orders for the last 7 days
        order_data = []
        for day in last_7_days:
            count = Order.objects.filter(created_at__date=day).count()
            order_data.append(count)

        # Optional: user registrations per week
        user_data = []
        for day in last_7_days:
            count = User.objects.filter(date_joined__date=day).count()
            user_data.append(count)

        extra_context = extra_context or {}
        extra_context.update({
            'total_users': User.objects.count(),
            'total_products': Product.objects.count(),
            'total_orders': Order.objects.count(),
            'order_labels': [d.strftime("%a") for d in last_7_days],
            'order_data': order_data,
            'user_data': user_data,
        })

        return TemplateResponse(request, "admin/index.html", extra_context)


# Register the custom admin site instance
custom_admin_site = CustomAdminSite(name="custom_admin")
