from django.db import models
from django.contrib import admin
from django.contrib.auth.models import User
# Create your models here.

class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    bio=models.TextField(blank=True)


class Requsts(models.Model):
    STATUS_CHOICES = (
        ('waiting', 'Ожидание'),
        ('active', 'Обслуживается'),
        ('done', 'Завершена'),
    )
    client=models.ForeignKey(User,on_delete=models.CASCADE)
    service=models.CharField(max_length=200)
    queue_number=models.BigIntegerField(blank=True,null=True)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='waiting')

    def __str__(self):
        return f'Client--{self.client}---Service--{self.service}'


class RequestAdmin(admin.ModelAdmin):
    list_display=['client','service','queue_number','status']


class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)


class RequestHistory(models.Model):
    status_choices=(
        ('Waiting','Ожидание'),
        ('active','Обслуживается'),
        ('done','Завершена')
    )
    request = models.ForeignKey(Requsts, on_delete=models.CASCADE)
    old_status=models.CharField(max_length=50,choices=status_choices)
    new_status=models.CharField(max_length=50,choices=status_choices)
    changed_at = models.DateTimeField(auto_now_add=True)