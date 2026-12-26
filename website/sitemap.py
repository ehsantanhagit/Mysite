from django.contrib import sitemap
from django.urls import reverse

class StaticViewSitemap(sitemap,sitemap):
    priority = 0.5
    changefreq = 'daily'

    def items(self):
        return ['website:index' , 'website:about' , 'website:contact']

    def location (self,item):
        return reverse(item)