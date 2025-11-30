from django.shortcuts import render

# Create your views here.
def base(request):
    return render(request,'base.html')
def cv_create(request):
    return render(request,'cv_create.html')
def cv_detail(request):
    return render(request,'cv_detail.html')
def cv_pdf(request):
    return render(request,'cv_pdf.html')
def mentor_detail(request):
    return render(request,'mentor_detail.html')
def mentor_list(request):
    return render(request,'mentor_list.html')
def mpesa_failed(request):
    return render(request,'mpesa_failed.html')
def mpesa_pending(request):
    return render(request,'mpesa_pending.html')
def send_request(request):
    return render(request,'send_request.html')
def signup(request):
    return render(request,'signup.html')