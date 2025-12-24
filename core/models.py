from django.db import models
from django.utils import timezone


class Project(models.Model):
    SERVICE_SAND_FINISH = "SAND_FINISH"
    SERVICE_INSTALL = "INSTALL"
    SERVICE_REPAIR = "REPAIR"

    SERVICE_CHOICES = [
        (SERVICE_SAND_FINISH, "Sand & Finish"),
        (SERVICE_INSTALL, "Install"),
        (SERVICE_REPAIR, "Repair"),
    ]

    STATUS_PENDING = "PENDING"
    STATUS_IN_PROGRESS = "IN_PROGRESS"
    STATUS_DONE = "DONE"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_IN_PROGRESS, "In Progress"),
        (STATUS_DONE, "Done"),
    ]

    created_at = models.DateTimeField(default=timezone.now, editable=False)

    client_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)

    service = models.CharField(max_length=20, choices=SERVICE_CHOICES)
    sqft = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    status = models.CharField(
        max_length=12,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )

    def __str__(self):
        return f"{self.client_name} - {self.get_service_display()}"

