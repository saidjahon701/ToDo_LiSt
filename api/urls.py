from todo.urls import urlpatterns as todo
from users.urls import urlpatterns as users
app_name = 'api'

urlpatterns = [

]

urlpatterns += todo
urlpatterns += users