from django.contrib import admin
from .models import BlogPost

class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_date', 'updated_date')
    list_filter = ('created_date', 'updated_date', 'author')
    search_fields = ('title', 'author', 'content')
    readonly_fields = ('created_date', 'updated_date')
    fieldsets = (
        ('Post Information', {
            'fields': ('title', 'author', 'content')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Dates', {
            'fields': ('created_date', 'updated_date'),
            'classes': ('collapse',)
        }),
    )

admin.site.register(BlogPost, BlogPostAdmin)
