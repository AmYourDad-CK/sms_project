from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.http import HttpResponse


def home(request):
    return HttpResponse("""
        <h1>Student Management System</h1>
        <p>Welcome to SMS Project</p>
        <a href="/admin/">Go to Admin Panel</a>
    """)


urlpatterns = [
    path("", home, name="home"),
    path('admin/', admin.site.urls),
    path('departments/', include('departments.urls')),
    path('students/', include('students.urls')),
    path('courses/', include('courses.urls')),
]

# Serve uploaded media files while DEBUG=True (development only)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

