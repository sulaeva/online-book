from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SubjectViewSet, GradeViewSet, BookViewSet, AudioViewSet, TeacherViewSet, RegisterView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


router = DefaultRouter()
router.register(r'subject', SubjectViewSet)
router.register(r'grade', GradeViewSet)
router.register(r'book', BookViewSet)
router.register(r'audio', AudioViewSet)
router.register(r'teacher', TeacherViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]