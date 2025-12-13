from django.contrib import admin
from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin, GroupAdmin
from .models import Course, Lesson, Question, Choice, Submission

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4
    fields = ['choice_text', 'is_correct']

class QuestionInline(admin.StackedInline):
    model = Question
    extra = 1
    fields = ['question_text', 'points']
    inlines = [ChoiceInline]
    show_change_link = True

class QuestionAdmin(admin.ModelAdmin):
    list_display = ['question_text', 'lesson', 'points']
    list_filter = ['lesson', 'points']
    search_fields = ['question_text']
    inlines = [ChoiceInline]
    
    fieldsets = [
        ('Question Details', {
            'fields': ['lesson', 'question_text', 'points']
        }),
    ]

class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 1
    fields = ['title', 'content', 'order']
    inlines = [QuestionInline]
    show_change_link = True

class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order']
    list_filter = ['course']
    search_fields = ['title', 'content']
    inlines = [QuestionInline]
    
    fieldsets = [
        ('Lesson Details', {
            'fields': ['course', 'title', 'content', 'order']
        }),
    ]

class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'description_short']
    search_fields = ['name', 'description']
    inlines = [LessonInline]
    
    def description_short(self, obj):
        return obj.description[:50] + '...' if len(obj.description) > 50 else obj.description
    description_short.short_description = 'Description'

class ChoiceAdmin(admin.ModelAdmin):
    list_display = ['choice_text', 'question', 'is_correct']
    list_filter = ['is_correct', 'question__lesson']
    search_fields = ['choice_text', 'question__question_text']
    
    fieldsets = [
        ('Choice Details', {
            'fields': ['question', 'choice_text', 'is_correct']
        }),
    ]

class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['user', 'question', 'selected_choice', 'is_correct', 'submitted_at']
    list_filter = ['is_correct', 'submitted_at', 'user']
    readonly_fields = ['user', 'question', 'selected_choice', 'submitted_at']
    search_fields = ['user__username', 'question__question_text']
    
    fieldsets = [
        ('Submission Details', {
            'fields': ['user', 'question', 'selected_choice', 'submitted_at']
        }),
    ]
    
    def is_correct(self, obj):
        return obj.selected_choice.is_correct
    is_correct.boolean = True

# Register all models
admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice, ChoiceAdmin)
admin.site.register(Submission, SubmissionAdmin)

# Already registered by Django, but we need to import them
# These are the 7 imported classes mentioned in the task
# 1. admin
# 2. User
# 3. Group
# 4. UserAdmin
# 5. GroupAdmin
# Plus our custom models: Course, Lesson, Question, Choice, Submission