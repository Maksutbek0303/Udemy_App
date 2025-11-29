from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileAPIView, UserProfileEditAPIView, CategoryListAPIView, CategoryDetailAPIView,
                    SubCategoryListAPIView, SubCategoryDetailAPIView, CourseListAPIView,
                    CourseDetailAPIView, LessonViewSet, AssignmentViewSet,ExamListAPIView,
                    ExamDetailAPIView, QuestionViewSet, OptionViewSet,  CertificateViewSet,
                    CourseCreateAPIView, CourseEditAPIView, ReviewCreateView, ReviewEditAPIView,
                    RegisterView, CustomLoginView, LogoutView)

router = routers.DefaultRouter()
router.register(r'lesson', LessonViewSet)
router.register(r'assignment', AssignmentViewSet)
router.register(r'question', QuestionViewSet)
router.register(r'option', OptionViewSet)
router.register(r'certificate', CertificateViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('subcategory/', SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategory/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='subcategory_detail'),
    path('course/', CourseListAPIView.as_view(), name='course_list'),
    path('course/<int:pk>/', CourseDetailAPIView.as_view(), name='course_detail'),
    path('exam/', ExamListAPIView.as_view(), name='exam_list' ),
    path('exam/<int:pk>/', ExamDetailAPIView.as_view(), name='exam_detail'),
    path('user/', UserProfileAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileEditAPIView.as_view(), name='user_edit'),
    path('course/create/', CourseCreateAPIView.as_view(), name='create_course'),
    path('course/create/<int:pk>/', CourseEditAPIView.as_view(), name='course_edit'),
    path('review/create/', ReviewCreateView.as_view(), name='review_create'),
    path('review/create/<int:pk>/', ReviewEditAPIView.as_view(), name='review_edit'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout')
]