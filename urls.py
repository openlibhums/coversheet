from django.urls import re_path

from plugins.coversheet import views


urlpatterns = [
    re_path(r'^manager/$', views.manager, name='coversheet_manager'),
    re_path(r'^upload/(?P<article_id>\d+)$', views.coversheet_upload, name='coversheet_upload'),
]
