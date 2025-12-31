from django.dispatch import receiver
from django.db.models.signals import *
from django.contrib.auth.models import User
from .models import *
from django.dispatch import Signal

@receiver(post_save,sender=User)
def create_user_profile(sender,instance,created,**kwargs):
    if created:
        Profile.objects.create(user=instance)



@receiver(post_save,sender=User)
def create_user_profile(sender,instance,created,**kwargs):
    if created:
        Requsts.objects.create(user=instance)



@receiver(post_save, sender=Requsts)
def set_queue_number(sender, instance, created, **kwargs):
    if created and instance.queue_number is None:
        last_request = Requsts.objects.order_by('-queue_number').first()

        next_queue = 1
        if last_request and last_request.queue_number:
            next_queue = last_request.queue_number + 1

        instance.queue_number = next_queue
        instance.save()


@receiver(post_save, sender=Requsts)
def move_queue(sender, instance, **kwargs):
    if instance.status == 'done':
        next_request = Requsts.objects.filter(
            status='waiting'
        ).order_by('queue_number').first()

        if next_request:
            next_request.status = 'active'
            next_request.save()



@receiver(post_save, sender=Requsts)
def notify_user(sender, instance, created, **kwargs):
    if instance.status == 'active':
        Notification.objects.create(
            user=instance.client,
            text='Ваша очередь началась'
        )

    if instance.status == 'done':
        Notification.objects.create(
            user=instance.client,
            text='Обслуживание завершено'
        )




@receiver(pre_save, sender=Requsts)
def log_history(sender, instance, **kwargs):
    if instance.pk:
        old = Requsts.objects.get(pk=instance.pk)
        if old.status != instance.status:
            RequestHistory.objects.create(
                request=instance,
                old_status=old.status,
                new_status=instance.status
            )


service_started = Signal()
service_finished = Signal()

@receiver(service_started)
def on_service_start(sender, request, **kwargs):
    request.status = 'active'
    request.save()

@receiver(service_finished)
def on_service_finish(sender, request, **kwargs):
    request.status = 'done'
    request.save()



@receiver(service_finished)
def on_service_finish(sender, request, **kwargs):
    request.status = 'done'
    request.save()



@receiver(post_delete, sender=User)
def cleanup_user(sender, instance, **kwargs):
    Notification.objects.filter(user=instance).delete()
    Requsts.objects.filter(client=instance).delete()