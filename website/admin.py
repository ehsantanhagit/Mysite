from django.contrib import admin
from website.models import Contact,Newsletter
# Register your models here.
class ContactAdmin(admin.ModelAdmin):
    date_hierarchy = "created_date"
    empty_value_display = "-empty-"
    list_display = ('name','email','subject','created_date')
    ordering = ['-created_date']
    list_filter = ('name','email',"massage")
    search_fields = ['name', 'email', 'subject']

admin.site.register(Contact, ContactAdmin)
admin.site.register(Newsletter)
class Newsletter(admin.ModelAdmin):
    list_display = ('email',)
    search_fields = ['email']
