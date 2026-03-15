from django.shortcuts import render, redirect, get_object_or_404
from .forms import PollForm
from .models import PollModel

def home(request):
	data = PollModel.objects.all()
	return render(request, "home.html", {"data":data})

def create(request):
	if request.method == "POST":
		data = PollForm(request.POST)
		if data.is_valid():
			data.save()
			msg = "poll created"
			fm = PollForm()
			return render(request, "create.html", {"msg": msg, "fm": fm})
		else:
			msg = "poll issue"
			return render(request, "create.html", {"msg": msg, "fm": data})

	else:
		fm = PollForm()
		return render(request, "create.html", {"fm":fm})

def vote(request, i=None):
	data = PollModel.objects.get(id = i)
	if request.method == "POST":
		v =  request.POST.get("v")
		if v == "op1":
			data.op1c += 1
	
		elif v == "op2":
			data.op2c += 1

		else:
			data.op3c += 1
		data.save()
		return redirect("home")

	else:
		return render(request, "vote.html", {"data": data})

def result(request, i=None):
    data = PollModel.objects.get(id=i)
    return render(request, "result.html", {"data": data})


def delete(request, i=None):
    data = get_object_or_404(PollModel, id=i)
    data.delete()
    return redirect("home")
