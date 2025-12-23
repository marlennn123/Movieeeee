from rest_framework.routers import SimpleRouter
from django.urls import path, include
from .views import (UserProfileListAPIView, UserProfileDetailAPIView, CategoryListAPIView, GenreListAPIView,
                    GenreDetailAPIView, CategoryDetailAPIView,
                    CountryListAPIView, CountryDetailAPIView, DirectorListAPIView, DirectorDetailAPIView,
                    ActorListView, ActorDetailView,
                    MovieListAPIView, MovieDetailAPIView,ReviewViewSet, ReviewLikeViewSet,
                    HistoryViewSet)

router = SimpleRouter()
router.register('reviews', ReviewViewSet)
router.register('review-likes', ReviewLikeViewSet)
router.register('history', HistoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('genre/', GenreListAPIView.as_view(), name='genre_list'),
    path('genre/<int:pk>/', GenreDetailAPIView.as_view(), name='genre_detail'),
    path('movie/', MovieListAPIView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailAPIView.as_view(), name='movie_detail'),
    path('country/', CountryListAPIView.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailAPIView.as_view(), name='country_detail'),
    path('director/', DirectorListAPIView.as_view(), name='director_list'),
    path('director/<int:pk>/', DirectorDetailAPIView.as_view(), name='director_detail'),
    path('actor/', ActorListView.as_view(), name='actor_list'),
    path('actor/<int:pk>/', ActorDetailView.as_view(), name='actor_detail'),
    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail')

]
