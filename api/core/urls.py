from django.urls import path
from .views import ping, ProdutoCreateView

urlpatterns = [
    path("ping/", ping, name="ping"),
    path("produtos/", ProdutoCreateView.as_view(), name="produtos"),
]