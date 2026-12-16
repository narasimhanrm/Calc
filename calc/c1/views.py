from django.shortcuts import render


def home(request):
    """Render the calculator page."""
    return render(request, 'calc.html')
