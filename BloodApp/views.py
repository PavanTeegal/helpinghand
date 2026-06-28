from django.shortcuts import render
from .models import BloodDonor
from datetime import date
import random
from django.core.mail import send_mail
from django.conf import settings



# Create your views here.

def bloodapp(request):
    return render(request,'bloodapp.html')

def donerregister(request):
    if request.method=="POST":
        did=int(request.POST.get('did'))
        dname=request.POST.get('dname')
        gender=request.POST.get('gender')
        age=int(request.POST.get('age'))
        phone=request.POST.get('phone')
        email=request.POST.get('email')
        bgroup=request.POST.get('bgroup')
        state=request.POST.get('state')
        city=request.POST.get('city')
        pwd=int(request.POST.get('pwd'))
        e1=BloodDonor(did=did,dname=dname,gender=gender,age=age,phone=phone,email=email,bgroup=bgroup,state=state,city=city,pwd=pwd)
        e1.save()
        return render(request,'donerregister.html',{'msg':"successfully registered"})
    return render(request,'donerregister.html')





def login3(request):
    if request.method == "POST":
        btn = request.POST.get('btn')


        if btn == 'login':
            dname = request.POST.get('dname')
            pwd = request.POST.get('pwd')

            user = BloodDonor.objects.filter(dname=dname, pwd=pwd).first()

            if user:
                # store user in session (recommended)
                request.session['did'] = user.did

                return render(request, 'donupdate.html', {'res': user})
            else:
                return render(request, 'login3.html', {'msg': 'Invalid Username or Password'})


        elif btn == 'search':
            did = request.POST.get('did')

            if did:
                res = BloodDonor.objects.get(did=int(did))
                return render(request, 'donupdate.html', {'res': res})
            else:
                return render(request, 'donupdate.html', {'msg': 'Enter ID'})



        elif btn == 'updatehere':
            did = int(request.POST.get('did'))
            user = BloodDonor.objects.get(did=did)

            today = date.today()

            # ✅ check last donation
            if user.last_donation_date:
                diff_days = (today - user.last_donation_date).days

                if diff_days < 90:
                    remaining = 90 - diff_days
                    return render(request, 'donupdate.html', {
                        'msg': f"❌ Cannot donate. Wait {remaining} days",
                        'res': user
                    })

            # ✅ allow donation
            user.last_donation_date = today
            user.state = request.POST.get('state')
            user.city = request.POST.get('city')
            user.save()

            return render(request, 'donupdate.html', {
                'msg': "✅ Donation Successful",
                'res': user
            })
        else:
            return render(request, 'bloodapp.html')

    return render(request, 'login3.html')
def submit(request):
    if request.method=="POST":
        bgroup=request.POST.get('bgroup')
        res=BloodDonor.objects.filter(bgroup=bgroup)
        if res.exists():
            return render(request,'submit.html',{'res':res})
        else:
            return render(request,'submit.html',{'msg':'record does not exist'})
    return render(request,'submit.html')

