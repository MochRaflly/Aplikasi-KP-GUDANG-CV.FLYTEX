from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, default='admin')

    def __str__(self):
        return f"{self.user.username} - {self.role}"

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()

class KepalaLab(models.Model):
    nik = models.CharField(max_length=20, unique=True)
    nama = models.CharField(max_length=100)
    periode = models.CharField(max_length=50)

    def __str__(self):
        return self.nama

    class Meta:
        verbose_name_plural = "Kepala Lab"

class Prodi(models.Model):
    kode_pedoman = models.CharField(max_length=20)
    kode_prodi = models.CharField(max_length=20, unique=True)
    nama_prodi = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_prodi

    class Meta:
        verbose_name_plural = "Prodi"
