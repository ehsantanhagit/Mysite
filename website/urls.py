from website.views import *
from django.urls import path


urlpatterns = [
    path('',index_viewe),
    path('about',about_viewe),
    path('contact',contact_viewe)
]
