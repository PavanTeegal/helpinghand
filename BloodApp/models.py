from django.db import models

# Create your models here.
class BloodDonor(models.Model):
    did=models.IntegerField(primary_key=True)
    dname=models.TextField(max_length=20)
    gender=models.TextField(max_length=6)
    age=models.IntegerField(max_length=5)
    phone=models.TextField(max_length=10)
    email=models.TextField(max_length=20)
    bgroup=models.TextField(max_length=5)
    state=models.TextField(max_length=20)
    city=models.TextField(max_length=20)
    pwd=models.IntegerField(max_length=8)
    last_donation_date = models.DateField(null=True, blank=True)

