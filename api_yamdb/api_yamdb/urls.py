from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

<<<<<<< HEAD
=======

>>>>>>> 36593b3cb7cf5d3f5cdb7eae10c260a3bc6a3cb1
urlpatterns = [
    path('admin/', admin.site.urls),
    path(
        'redoc/',
        TemplateView.as_view(template_name='redoc.html'),
        name='redoc'
    ),
<<<<<<< HEAD
    path('api/v1/', include('api.urls')),
=======
    path('api/', include('api.urls')),
>>>>>>> 36593b3cb7cf5d3f5cdb7eae10c260a3bc6a3cb1
]
