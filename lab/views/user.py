from lab.permissions import IsAuthDoneOrVerified,IsSuperUser
from lab.models import User,UserConfirmation,VERIFIED,DONE
from lab.utils import MyResponce,send_code_to_email
from lab.serializers import RegistrationSerializer,ValidationSerializer,FullUpdateSerializer,LoginSerializer,\
UpdatePasswordSerializer,TotalyDeleteSerializer,SetAdminSerializer,UsersSerializer

from rest_framework.permissions import IsAuthenticated,IsAdminUser
from rest_framework.generics import UpdateAPIView,DestroyAPIView,ListAPIView,RetrieveAPIView
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from drf_spectacular.utils import extend_schema
from django.shortcuts import get_object_or_404


############  AUTHENTICATION  #######################

@extend_schema(tags=["Authentication"])
class StartRegistration(APIView):
    serializer_class = RegistrationSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data.get('email')
        user=User.objects.create(email=email)
        send_code_to_email(user.email,user.get_verify_code())
        
        return MyResponce.success(
            message="Code has been sent to your email address",
            data=user.get_token()
        )


@extend_schema(tags=["Authentication"])
class VerificationProccess(APIView):
    serializer_class = ValidationSerializer
    permission_classes = [IsAuthenticated]

    def post(self,request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        confirmation=UserConfirmation.objects.filter(user=request.user).order_by("-created_at").first()
        code=serializer.validated_data.get('code')

        if code == confirmation.code and confirmation.is_expired():
          request.user.status=VERIFIED
          request.user.save()
          return MyResponce.success(
              message="Code Verified successfully",
              data=request.user.get_token()
              )
        
        return MyResponce.error("Code is invalid or expired")
        

@extend_schema(tags=["Authentication"])
class FullUpadteUser(UpdateAPIView):
    queryset=User.objects.all()
    permission_classes=[IsAuthDoneOrVerified]
    serializer_class=FullUpdateSerializer

    def get_object(self):
        return self.request.user

    def perform_update(self, serializer):
        user = serializer.save(updated_by=self.request.user)

        if user.status != DONE:
            user.status = DONE
            user.save()


@extend_schema(tags=["Authentication"])
class LoginUser(APIView):
    serializer_class=LoginSerializer
    def post(self,request):
        serializer=self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        user=authenticate(
            username=serializer.validated_data.get("username"),
            password=serializer.validated_data.get("password")
        )
        if user:
            return MyResponce.success(
                message="You logged in to your account",
                data=user.get_token()
            )
        return MyResponce.error(f"Invalid password or email or username was entered")


@extend_schema(tags=["Authentication"])
class UpdatePassword(APIView):
    serializer_class=UpdatePasswordSerializer
    permission_classes=[IsAuthDoneOrVerified ,]

    def patch(self,request):
        serializer=self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        user=User.objects.filter(username=request.user.username).first()

        if user.status != DONE:
            user.status=DONE
        user.set_password(serializer.validated_data.get('password'))
        user.save()
        
        return MyResponce.success(
            message="Password updated successfully",
        )


@extend_schema(tags=["Authentication"])
class ResendVerificationCode(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        user_conf = (
            UserConfirmation.objects
            .filter(user=user)
            .order_by('-created_at')
            .first()
        )

        if not user_conf.is_expired():
            user.get_verify_code()
            return MyResponce.success(
                message="Confirmation code has been resent to your email",
                data=user.get_token()
            )

        return MyResponce.error(
            "Confirmation code has not expired yet"
        )

 

#######################  USER ############################


@extend_schema(tags=["User"])
class SoftDelete(APIView):
    permission_classes = [IsAdminUser]

    def delete(self, request, pk):
        user = get_object_or_404(User, pk=pk, is_superuser=False , is_staff=False)
        print(user)

        if not user.is_active:
            return MyResponce.error("User already deactivated")

        user.is_active = False
        user.save()

        return MyResponce.success(
            message="User deactivated successfully"
        )


@extend_schema(tags=["User"])
class ActivateUser(APIView):
    permission_classes=[IsAdminUser]

    def patch(self,request,pk):
        user = get_object_or_404(User, pk=pk, is_superuser=False)

        if user.is_active:
            return MyResponce.error("User is active")

        user.is_active = True
        user.save()

        return MyResponce.success(
            message="User activated successfully"
        )


@extend_schema(tags=["User"])
class TotallyDelete(APIView):
    permission_classes = [IsAdminUser]
    serializer_class = TotalyDeleteSerializer

    def delete(self, request, pk):
        serializer = self.serializer_class(data={"pk": pk})
        serializer.is_valid(raise_exception=True)

        User.objects.filter(pk=serializer.validated_data["pk"]).delete()

        return MyResponce.success(
            message="User deleted successfully"
        )


@extend_schema(tags=["User"])
class SetAdmin(APIView):

    permission_classes = [IsSuperUser]
    serializer_class=SetAdminSerializer

    def patch(self,request):
        serializer = self.serializer_class(data={"pk": request.data.get("pk")})
        serializer.is_valid(raise_exception=True)

        user=User.objects.filter(pk=serializer.validated_data["pk"]).first()
        user.is_staff=True
        user.save()

        return MyResponce.success(
            message="User has been set as admin successfully"
        )


@extend_schema(tags=["User"])
class DeleteForSuperUser(DestroyAPIView):
    queryset=User.objects.all()
    permission_classes = [IsSuperUser]


@extend_schema(tags=["User"])
class AllUsers(ListAPIView):
    queryset=User.objects.all()
    permission_classes = [IsAdminUser,IsSuperUser,IsAuthDoneOrVerified]
    serializer_class = UsersSerializer


@extend_schema(tags=["User"])
class GetUser(RetrieveAPIView):
    queryset=User.objects.all()
    permission_classes = [IsAdminUser,IsSuperUser,IsAuthDoneOrVerified]
    serializer_class = UsersSerializer