from django.db import models
from django.contrib.auth.models import User  

class Medicine(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=100)
    expiry_date = models.DateField()
    quantity = models.IntegerField()
    times_per_day = models.PositiveIntegerField(default=1)
    dose_times = models.JSONField(default=list)
    taken_doses = models.JSONField(default=dict)

    def __str__(self):
        return self.name
