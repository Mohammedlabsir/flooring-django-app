from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProjectForm
from .models import Project


@login_required
def home(request):
    q = request.GET.get("q", "").strip()
    service = request.GET.get("service", "").strip()

    projects = Project.objects.all().order_by("-created_at")

    if q:
        projects = projects.filter(
            Q(client_name__icontains=q) |
            Q(phone__icontains=q) |
            Q(email__icontains=q)
        )

    if service:
        projects = projects.filter(service=service)

    # Create
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = ProjectForm()

    return render(
        request,
        "core/home.html",
        {
            "form": form,
            "projects": projects,
            "q": q,
            "service_filter": service,
            "service_choices": Project.SERVICE_CHOICES,
        },
    )


@login_required
def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = ProjectForm(instance=project)

    return render(request, "core/edit.html", {"form": form, "project": project})


@login_required
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if request.method == "POST":
        project.delete()
        return redirect("home")

    return render(request, "core/confirm_delete.html", {"project": project})


def login_view(request):
    error = ""
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("home")
        error = "Invalid username or password"

    return render(request, "core/login.html", {"error": error})


def logout_view(request):
    logout(request)
    return redirect("login")




