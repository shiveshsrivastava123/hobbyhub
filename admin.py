from django.contrib import admin
from .models import HobbyGroup, Event, Post, Interest, UserProfile, Message, Notification

@admin.register(HobbyGroup)
class HobbyGroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_by', 'created_at') 
    search_fields = ('name', 'description')
    list_filter = ('created_at', 'interests')

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by', 'date', 'location') 
    search_fields = ('title', 'description')
    list_filter = ('date', 'group')

admin.site.register(Post)
admin.site.register(Interest)
admin.site.register(UserProfile)
admin.site.register(Message)
admin.site.register(Notification)