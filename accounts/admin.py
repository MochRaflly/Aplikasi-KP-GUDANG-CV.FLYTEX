from django.contrib import admin
from .models import Profile, KepalaLab, Prodi

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    list_filter = ('role',)

@admin.register(KepalaLab)
class KepalaLabAdmin(admin.ModelAdmin):
    list_display = ('nama', 'nik', 'periode')
    search_fields = ('nama', 'nik')

@admin.register(Prodi)
class ProdiAdmin(admin.ModelAdmin):
    list_display = ('nama_prodi', 'kode_prodi', 'kode_pedoman')
    search_fields = ('nama_prodi', 'kode_prodi')
