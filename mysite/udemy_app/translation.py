from .models import (UserProfile, Category, SubCategory,
                     Course, Lesson, Assignment, Exam,
                     Question, Option)

from modeltranslation.translator import TranslationOptions,register

@register(UserProfile)
class UserProfileTranslationOptions(TranslationOptions):
    fields = ('bio',)

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)

@register(SubCategory)
class SubCategoryTranslationOptions(TranslationOptions):
    fields = ('subcategory_name',)

@register(Course)
class CourseTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


@register(Lesson)
class LessonTranslationOptions(TranslationOptions):
    fields = ('title', 'content')

@register(Assignment)
class AssignmentTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


@register(Exam)
class ExamTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(Question)
class QuestionTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(Option)
class OptionTranslationOptions(TranslationOptions):
    fields = ('option_name',)