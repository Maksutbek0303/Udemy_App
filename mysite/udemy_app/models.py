from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from multiselectfield import MultiSelectField


class UserProfile(AbstractUser):
    ROLE_CHOICES = (
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    profile_picture = models.ImageField(upload_to='avatar')
    phone_number = PhoneNumberField(null=True, blank=True)
    bio = models.TextField(null=True, blank=True)

    def str(self):
        return f'{self.first_name}'

class Category(models.Model):
    category_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    subcategory_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.subcategory_name


class Course(models.Model):
    LEVEL_CHOICES = (
        ('beginner', 'Beginner'),
        ('middle', 'Middle'),
        ('advanced', 'Advanced'),
    )
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='courses')
    title = models.CharField(max_length=255)
    course_image = models.ImageField(upload_to='course_images')
    description = models.TextField()
    level = MultiSelectField(choices=LEVEL_CHOICES, max_length=20)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_by = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    def __str__(self):
        return self.title


    def get_avg_rating(self):
        rating = self.reviews.all()
        if rating.exists():
            return round(sum([i.rating for i in rating]) / rating.count(), 2)
        return 0

    def get_count_people(self):
        ratings = self.reviews.all()
        if ratings.exists():
            if ratings.count() > 3:
                return f'3+'
            elif ratings.count():
                return ratings.count()
        return 0


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    video_url = models.URLField()
    content = models.TextField()

    def str(self):
        return self.title


class Assignment(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='assignments')
    title = models.CharField(max_length=255)
    description = models.TextField()
    due_date = models.DateTimeField()
    students = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return self.title


class Exam(models.Model):
    title = models.CharField(max_length=255)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    passing_score = models.IntegerField()
    duration = models.DurationField()


class Question(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='questions')
    title = models.TextField()


class Option(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    option_name = models.CharField(max_length=255)
    is_correct = models.BooleanField(default=False)


class Certificate(models.Model):
    student = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    issued_at = models.DateTimeField(auto_now_add=True)
    certificate_url = models.FileField()


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=[(i,str(i))for i in range(1,6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.course}'