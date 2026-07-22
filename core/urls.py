
from django.contrib import admin
from django.urls import path
from django.views.generic import detail
from django.conf import settings
from django.conf.urls.static import static

from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
]

urlpatterns += [
    path('', article_list_view, name='article_list'),
    path('article/<int:pk>/', article_detail_view, name='article_detail'),
    path('contact/', contact_view, name='contact'),
    path('subscribe/', newsletter_subscribe_view, name='newsletter_subscribe'),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)