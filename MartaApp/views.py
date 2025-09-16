from django.shortcuts import render
from .forms import RegistrationForm

def registration_view(request):
  if request.method =='POST':
    form = RegistrationForm(request.POST)
  if form.is_valid():
    username = form.cleaned_data['username']
    email = form.cleaned_data['email']
    password = form.changed_data['password']
    confirm_password = form.changed_data['confirm_password']

    return render(request, 'registration_success.html', {
      'username':username,
      'email': email
    })  
  else:
    form = RegistrationForm()

    return render(request,'registration.html',{'form':form})
