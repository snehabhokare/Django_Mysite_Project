from django.urls import path
from . import views
app_name = 'polls'
urlpatterns = [
    path("",views.index,name='index'),
    path("<int:question_id>upvote/<int:choice_id>", views.upvote, name='upvote'),
    path("<int:question_id>downvote/<int:choice_id>", views.downvote, name='downvote'),
    path('add_question',views.add_question,name='add_question'),
    path('<int:question_id>/add_choice', views.add_choice, name='add_choice'),
    path("<int:question_id>/choice_delete/<int:choice_id>", views.choice_delete, name='choice_delete'),
    path("<int:question_id>/delete_question",views.delete_question,name='delete_question'),
    path("<int:question_id>/edit_question", views.edit_question, name='edit_question'),
]