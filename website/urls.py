from django.urls import path
from website.views import *


app_name = 'website'




urlpatterns = [
    path('',index_viewe,name='index'),
    path('about',about_viewe,name='about'),
    path('contact',contact_viewe,name='contact'),
    path('test',test_viewe,name='test'),
]
