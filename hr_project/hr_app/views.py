from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from .models import Jobapplication

# Create your views here.
class JobapplicationListView(ListView):
    model = Jobapplication
    template_name = 'jobapplication_list.html'
    context_object_name = 'jobapplications'
    
class JobapplicationCreateView(CreateView):
    model = Jobapplication
    template_name = 'jobapplication_form.html'
   
    fields="__all__"
    success_url = reverse_lazy('jobapplication_list')

class JobapplicationUpdateView(UpdateView):
    model = Jobapplication
    template_name = 'jobapplication_form.html'
    fields = '__all__'
    success_url = reverse_lazy('jobapplication_list')

class JobapplicationDeleteView(DeleteView):
    model = Jobapplication
    success_url = reverse_lazy('jobapplication_list')

class aboutPageView(ListView):
    model = Jobapplication
    template_name = 'about.html'
    context_object_name = 'about'

class contactPageView(ListView):
    model = Jobapplication
    template_name = 'contact.html'
    context_object_name = 'contact' 