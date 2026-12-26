from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from blog import sitemap

class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'daily'

    def items(self):
        return ['website:index' , 'website:about' , 'website:contact']

    def location (self,item):
        return reverse(item)