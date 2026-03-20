from django.shortcuts import render
from .models import Token

def home(request):
    token_display = None

    if request.method == 'POST':
        name = request.POST.get('name')
        service = request.POST.get('service')

        last_token = Token.objects.filter(service=service).last()

        if last_token:
            token_number = last_token.token_number + 1
        else:
            token_number = 1

        Token.objects.create(
            name=name,
            service=service,
            token_number=token_number
        )

        # prefix
        prefix = service[0].upper()
        token_display = f"{prefix}{token_number}"

    return render(request, 'home.html', {'token': token_display})