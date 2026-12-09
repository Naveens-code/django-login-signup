from django.shortcuts import render
from django.http import HttpResponse
from .models import Userdetails

# Create your views here.

def Loginpage(request):



    if request.method == 'POST':
        phone = request.POST.get('phonenumber')
        password = request.POST.get('password')

        print(phone)
        print(bool(password))

        try:
            obj = Userdetails.objects.get(number=phone)
            if obj.password == password:
                return render(request,'welcome.html',{'name':obj.name})
            else:
                return HttpResponse("Incorrect password")
        except Userdetails.DoesNotExist:
            return HttpResponse("user not found")
        

        return HttpResponse("Login submitted Sucessfully")
        # return render(request,'submit.html')
    
    return render(request,'index.html')

def signup(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phoneno')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirmpassword = request.POST.get('confirm')

        print(name)
        print(phone)

        if password == confirmpassword:

            obj = Userdetails()

            obj.name = name
            obj.number = phone
            obj.email = email
            obj.password = password

            obj.save ()

            return render(request,'welcome.html',{'name':name})

        else:
            return HttpResponse("password not matched")
        


        
    return render(request,'signup.html')


def verify(request):

    if request.method == 'POST':
        phone = request.POST.get('phoneno')
        # print("Entered phone:", phone)
        # print(phone)

        try:
            obj = Userdetails.objects.get(number = phone)

            #print("User found:", obj.name)


            request.session['reset_phone'] = phone

            return render(request,'newpassword.html')

        except Userdetails.DoesNotExist:

            print("PHONE NUMBER NOT FOUND")

            return render(request, 'signup.html')
    

    return render(request,'verify.html')


def newpassword(request):

    if request.method == 'POST':
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if password == confirm:
            phone = request.session['reset_phone']

            obj = Userdetails.objects.get(number=phone)

            obj.password = password

            obj.save()

            return HttpResponse("password updated sucessfully")

        else:

            return HttpResponse("password do not match")


    return render(request,'newpassword.html')




