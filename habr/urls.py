from django.contrib import admin
from django.urls import path,include
from articles import views as article_views
from users import views as user_views
from django.contrib.auth.views import LoginView, LogoutView
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include("users.urls")),
    path('', article_views.index, name='home'),
    path('bookmarks/', article_views.my_bookmarks, name='bookmarks'),
    path('article/<int:id>/', article_views.article_detail, name='article_detail'),
    path('article/edit/<int:id>/', article_views.edit_article, name='edit_article'),
    path('article/delete/<int:id>/', article_views.delete_article, name='delete_article'),
    path('create/', article_views.create_article, name='create_article'),
    path('rate/<int:article_id>/', article_views.rate_article, name='rate_article'),
    path('bookmark/<int:article_id>/', article_views.add_bookmark, name='bookmark'),
    path('user/<str:username>/', article_views.profile, name='profile'),
    path('register/', user_views.register, name='register'),
    path('category/<slug:slug>/', article_views.category_page, name='category'),
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)