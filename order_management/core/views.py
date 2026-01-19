from rest_framework import generics, viewsets
from django.contrib.auth import get_user_model
from .models import Product, Order
from .serializers import (
    RegisterSerializer,
    ProductSerializer,
    OrderSerializer
)
from .auth_permissions import IsAdmin, IsCustomer

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = []


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdmin]


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Order.objects.all()
        return Order.objects.filter(customer=user)

    def get_permissions(self):
        if self.action == 'create':
            return [IsCustomer()]
        return super().get_permissions()

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [IsAdmin]    
