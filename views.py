from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import UserRegistrationForm, UserLoginForm
from .models import CustomUser

class SignUpView(CreateView):
    model = CustomUser
    form_class = UserRegistrationForm
    template_name = 'users/signup.html'
    success_url = reverse_lazy('login')

def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                # Redirect based on user type
                if user.user_type == 'PATIENT':
                    return redirect('patient_dashboard')
                else:
                    return redirect('doctor_dashboard')
    else:
        form = UserLoginForm()
    return render(request, 'users/login.html', {'form': form})

@login_required
def patient_dashboard(request):
    if request.user.user_type != 'PATIENT':
        return redirect('doctor_dashboard')
    return render(request, 'users/patient_dashboard.html')

@login_required
def doctor_dashboard(request):
    if request.user.user_type != 'DOCTOR':
        return redirect('patient_dashboard')
    return render(request, 'users/doctor_dashboard.html')
