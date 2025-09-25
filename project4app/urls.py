from django.urls import path


from project4app import views

urlpatterns=[
    path('',views.index,name="fun2"),
    path('todo',views.todo,name="new"),
    path('view',views.todo_view,name="view_data"),
    path('delete/<int:id>/',views.delete_data,name="delete"),
    path('update/<int:id>/',views.update_data,name="update"),
    
]

