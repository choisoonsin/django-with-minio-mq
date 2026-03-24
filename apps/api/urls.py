from django.urls import path, include

urlpatterns = [
    path('todo/', include('apps.api.todo.urls')),
    path('files/', include('apps.api.files.urls')),
]