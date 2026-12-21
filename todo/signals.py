from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile



@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
        print(f"Profile created for user: {instance.username}")
    
    else:
        # Users created before the Profile model existed have no profile yet.
        Profile.objects.get_or_create(user=instance)
        
        

@receiver(pre_save, sender=User)
def send_pre_notification(sender, instance, **kwargs):
    print(f"Pre-save signal triggered for user: {instance.username}")
    