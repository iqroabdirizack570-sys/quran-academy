from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.views import LoginView
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST

from .forms import RegisterForm, MemorizationProgressForm
from .models import Attendance, Course, Enrollment, MemorizationProgress


def home(request):
    courses = Course.objects.filter(is_active=True)[:3]
    return render(request, "academy/home.html", {"courses": courses})


def courses(request):
    all_courses = Course.objects.filter(is_active=True)
    enrolled_ids = []
    if request.user.is_authenticated:
        enrolled_ids = list(
            Enrollment.objects.filter(student=request.user).values_list("course_id", flat=True)
        )
    return render(
        request,
        "academy/courses.html",
        {"courses": all_courses, "enrolled_ids": enrolled_ids},
    )


def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your account has been created. Welcome to Quran Academy!")
        return redirect("dashboard")
    return render(request, "academy/register.html", {"form": form})


class AcademyLoginView(LoginView):
    template_name = "academy/login.html"
    redirect_authenticated_user = True
    next_page = reverse_lazy("dashboard")


@login_required
@require_POST
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id, is_active=True)
    Enrollment.objects.get_or_create(student=request.user, course=course)
    messages.success(request, f"You are enrolled in {course.title}.")
    return redirect("dashboard")


@login_required
def dashboard(request):
    form = MemorizationProgressForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            record = form.save(commit=False)
            record.student = request.user
            record.save()
            messages.success(request, "Your memorization progress has been saved.")
            return redirect("dashboard")

    enrollments = Enrollment.objects.filter(student=request.user).select_related("course")
    progress = MemorizationProgress.objects.filter(student=request.user)[:8]
    attendance = Attendance.objects.filter(student=request.user)[:5]
    return render(
        request,
        "academy/dashboard.html",
        {
            "enrollments": enrollments,
            "progress": progress,
            "attendance": attendance,
            "form": form,
        },
    )


def is_staff_user(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(is_staff_user, login_url="login")
def admin_dashboard(request):
    context = {
        "student_count": Enrollment.objects.values("student_id").distinct().count(),
        "course_count": Course.objects.count(),
        "enrollment_count": Enrollment.objects.count(),
        "progress_count": MemorizationProgress.objects.count(),
        "recent_enrollments": Enrollment.objects.select_related("student", "course")[:8],
    }
    return render(request, "academy/admin_dashboard.html", context)
