from django.db import models
from django.db.models import Q

class Visitor(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    purpose = models.TextField()
    check_in_time = models.DateTimeField(auto_now_add=True)
    check_out_time = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['phone'],
                condition=Q(check_out_time__isnull=True),
                name='unique_phone_per_active_visit'
            )
        ]

    def __str__(self):
        return f"{self.name} - {self.phone}"
