from django import template
from blog.models import Post 

register = template.Library()

@register.simple_tag(name='template')
def funcion():
    posts = Post.objects.filter(status=1).count()
    return posts

@register.simple_tag(name='posts')
def funcion():
    posts = Post.objects.filter(status=1).count()
    return posts

@register.filter
def snipped(value,arg=20):
    return value [:arg] + "..."

@register.inclusion_tag('blog/blog-popular-posts.html')
def latestposts(arg=3):
    posts = Post.objects.filter(status=1).order_by('published_date')[:arg]
    return {'posts':posts}