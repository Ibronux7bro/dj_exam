from django.db import models

# Create your models here.
from common.models import BaseModel

class Permission(BaseModel):
    role = models.ForeignKey(
        'roles.Role',
        on_delete=models.CASCADE,
        related_name='permissions'
    )

    model_name = models.CharField(max_length=50)

    create = models.BooleanField(default=False)
    read = models.BooleanField(default=False)
    update = models.BooleanField(default=False)
    delete = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.role.name} - {self.model_name}"
