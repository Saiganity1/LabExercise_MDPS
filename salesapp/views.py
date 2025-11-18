from django.shortcuts import render


def index(request):
	return render(request, 'salesapp/index.html')


def about(request):
	return render(request, 'salesapp/about.html')


def contact(request):
	return render(request, 'salesapp/contact.html')


def login_page(request):
	# Placeholder static login page (not functional auth)
	return render(request, 'salesapp/login.html')

# Create your views here.
