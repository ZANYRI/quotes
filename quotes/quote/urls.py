from django.urls import path
from . import views

urlpatterns = [
    path('', views.quote_list, name='quote_list'),
    path('action/', views.QuoteVoteAPIView.as_view(), name='quote_vote'),
    path('add/', views.add_quote, name='add_quote'),
    path('top/', views.top_quotes, name='top_quotes'),
]
