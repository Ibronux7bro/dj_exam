from django.db import models

# Create your models here.
from common.models import BaseModel

class Role(BaseModel):
    STATUS = (
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    )

    name = models.CharField(max_length=100)
    parent_role = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='children'
    )
    status = models.CharField(max_length=10, choices=STATUS)

    def __str__(self):
        return self.name
