from django.db import models
from users.models import User
from services.models import Service


class Order(models.Model):
    STATUS_CHOICES = [
        ("new", "New"),
        ("accepted", "Accepted"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="orders"
    )

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name="orders"
    )

    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    comment = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"#{self.id} - {self.customer.username}"