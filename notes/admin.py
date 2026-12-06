
from django.contrib import admin
from .models import Note

class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'owner', 'created_at', 'is_important')
    search_fields = ('title', 'content')
    list_filter = ('subject',)

admin.site.register(Note, NoteAdmin)
