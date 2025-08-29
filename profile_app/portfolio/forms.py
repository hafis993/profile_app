from django import forms
from .models import Profile, Experience, Project


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio']   # only the fields that exist in your Profile model


class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = ['company', 'role', 'start_date', 'end_date']  # adjust to your Experience model


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description', 'link']  # adjust to your Project model
