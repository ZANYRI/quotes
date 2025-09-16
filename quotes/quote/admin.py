from django.contrib import admin
from .models import Source, Quote

from django.contrib.auth.models import User, Group
admin.site.unregister(User)
admin.site.unregister(Group)

@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
    list_display = ['name', 'type']

@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ['text', 'source', 'weight', 'likes', 'dislikes', 'views', 'created_at']

