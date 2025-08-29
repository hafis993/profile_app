from django.shortcuts import render, redirect, get_object_or_404
from .models import Profile, Experience, Project
from .forms import ProfileForm, ExperienceForm, ProjectForm


def home(request):
    profiles = Profile.objects.all()
    return render(request, 'portfolio/home.html', {'profiles': profiles})



# ---------------- PROFILE ----------------
def add_profile(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProfileForm()
    return render(request, 'portfolio/form.html', {'form': form})


def edit_profile(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'portfolio/form.html', {'form': form})


def delete_profile(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    if request.method == 'POST':
        profile.delete()
        return redirect('home')
    return render(request, 'portfolio/confirm_delete.html', {'object': profile})


def profile_list(request):
    profiles = Profile.objects.all()
    return render(request, 'portfolio/profile_list.html', {'profiles': profiles})
# ---------------- EXPERIENCE ----------------
def add_experience(request):
    if request.method == 'POST':
        form = ExperienceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ExperienceForm()
    return render(request, 'portfolio/form.html', {'form': form})


def edit_experience(request, pk):
    exp = get_object_or_404(Experience, pk=pk)
    if request.method == 'POST':
        form = ExperienceForm(request.POST, instance=exp)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ExperienceForm(instance=exp)
    return render(request, 'portfolio/form.html', {'form': form})


def delete_experience(request, pk):
    exp = get_object_or_404(Experience, pk=pk)
    if request.method == 'POST':
        exp.delete()
        return redirect('home')
    return render(request, 'portfolio/confirm_delete.html', {'object': exp})


# ---------------- PROJECT ----------------
def add_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProjectForm()
    return render(request, 'portfolio/form.html', {'form': form})


def edit_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'portfolio/form.html', {'form': form})


def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        project.delete()
        return redirect('home')
    return render(request, 'portfolio/confirm_delete.html', {'object': project})
