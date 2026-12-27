from django.contrib import admin
from blog.models import Post,Category,Comment
from django_summernote.admin import SummernoteModelAdmin

# Register your models here.
#@admin.register(Post)
class PostAdmin(SummernoteModelAdmin):
    date_hierarchy = "created_date"
    empty_value_display = "-empty-"
    list_display = ('title','counted_views','author','status','published_date','created_date')
    list_filter = ('status','author',)
    ordering = ['-created_date']
    search_fields = ['title', 'content']
    summernote_fields = ('content',)

class CommentAdmin(admin.ModelAdmin):
    date_hierarchy = "created_date"
    empty_value_display = "-empty-"
    list_display = ('name', 'email', 'post', 'created_date', 'approved')
    list_filter = ('approved','post',)
    search_fields = ('name', 'post', 'content')

admin.site.register(Category)
admin.site.register(Post,PostAdmin)
admin.site.register(Comment,CommentAdmin)
