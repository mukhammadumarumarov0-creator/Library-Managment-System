from django.urls import path
from lab.views import StartRegistration,VerificationProccess,FullUpadteUser,LoginUser,UpdatePassword,ResendVerificationCode,\
SoftDelete,ActivateUser,TotallyDelete,SetAdmin,DeleteForSuperUser,AllUsers,GetUser,GetAllBooksAPIView,BookDeleteUpdateAPIView,\
GetBookAPIView,CreateBookAPIView

urlpatterns = [
    # AUTHENTICATION 
    path("registration/",StartRegistration.as_view()),
    path("verification/",VerificationProccess.as_view()),
    path("update_user/",FullUpadteUser.as_view()),
    path("login/",LoginUser.as_view()),
    path("update_password/",UpdatePassword.as_view()),
    path("resend_code/",ResendVerificationCode.as_view()),

    # USER
    path('soft-delete/<int:pk>',SoftDelete.as_view()),
    path('activate_user/<int:pk>',ActivateUser.as_view()),
    path('delete_user/<int:pk>',TotallyDelete.as_view()),
    path('set_admin/',SetAdmin.as_view()),
    path('delete_for_superuser/<int:pk>',DeleteForSuperUser.as_view()),
    path('users/',AllUsers.as_view()),
    path('user/<int:pk>',GetUser.as_view()),


    # BOOK
    path('books/',GetAllBooksAPIView.as_view()),
    path('book/<int:pk>',GetBookAPIView.as_view()),
    path('book/<int:pk>',BookDeleteUpdateAPIView.as_view()),
    path('book/',CreateBookAPIView.as_view()),








    



]