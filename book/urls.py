from django.urls import include, path
from rest_framework import routers

from book.views import BookViewSet

router = routers.DefaultRouter()
router.register(r"books", BookViewSet)

urlpatterns = [
    path("", include(router.urls)),
]

app_name = "book"
