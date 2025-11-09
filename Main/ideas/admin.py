# Main/ideas/admin.py
from django.contrib import admin
from .models import Idea, IdeaComment

@admin.register(Idea)
class IdeaAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'status', 'created_at')
    list_filter = ('status', 'created_at', 'author')
    search_fields = ('title', 'description', 'author__username')

@admin.register(IdeaComment)
class IdeaCommentAdmin(admin.ModelAdmin):
    list_display = ('idea', 'author', 'created_at')
    search_fields = ('idea__title', 'author__username', 'comment')
