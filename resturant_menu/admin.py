from django.contrib import admin
from .models import Item

class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("meal", "status")
    lsit_filter = ("status",)
    search_fielsds = ("meal", "description")


admin.site.register(Item, MenuItemAdmin)