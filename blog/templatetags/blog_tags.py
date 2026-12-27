from django import template
from blog.models import Post ,Comment
from blog.models import Category

register = template.Library()

@register.simple_tag(name='template')
def funcion():
    posts = Post.objects.filter(status=1).count()
    return posts

@register.simple_tag(name='comments_count')
def function(pid):
    post = Post.objects.get(pk=pid,)
    return Comment.objects.filter(post = post.id,approved=True).count()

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

@register.inclusion_tag('blog/blog-post-categories.html')
def postcategories():
    posts = Post.objects.filter(status=1)
    categories = Category.objects.all()
    cat_dic = {}
    for name in categories:
        cat_dic[name]=posts.filter(category=name).count
    return {'categories':cat_dic}

