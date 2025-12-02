from django.shortcuts import render, get_object_or_404, redirect
from .forms import MessageForm

def contact_view(request):
    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("contact")
   
    
    return render(request, 'contact.html', {'form': form})