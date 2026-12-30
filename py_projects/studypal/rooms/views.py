from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import RoomForm, UserForm
from .models import Message, Room, Topic, User


def loginUser(req) :
    page = "login"
    if req.user.is_authenticated: 
        return redirect('rooms:room-home')

    if req.method == 'POST':
        # verify username & password
        username = req.POST.get('username').lower()
        password = req.POST.get('password')

        try:
            user = authenticate(req, username=username, password=password)
            if user is not None:
                login(req, user)
                return redirect('rooms:room-home')
        except:  # noqa: E722
             messages.error(req, "Username or Password doesn't exist")

    context = {'page': page}
    return render(req, "rooms/login-register.html", context)


def registerUser(req):
    page = "register"
    form = UserCreationForm()

    try:
        if req.method == 'POST':
            form = UserCreationForm(req.POST)
            if(form.is_valid):
                user = form.save(commit=False)
                user.username = user.username.lower()
                user.save()
                login(req, user)
                return redirect('rooms:room-home')
    except:  # noqa: E722
        messages.error(req, "An error occurred during registration ")
        
    context = {'page': page, 'form': form}
    return render(req, "rooms/login-register.html", context)


def logoutUser(req):
    logout(req)
    return redirect('rooms:room-home')


def roomHome(req: HttpRequest) -> HttpResponse :
   
    q = req.GET.get('q') if req.GET.get('q') != None else ""

    page ='home-page'
    room_discuss = Room.objects.filter( Q(topic__name__icontains=q) | Q(name__icontains=q) | Q(description__icontains=q))
    room_count = Room.objects.all().count()
    room_msgs = Message.objects.filter(Q(room__topic__name__icontains=q))
    topics = Topic.objects.all()


    context = { 
        'room_discuss': room_discuss, 
        'room_msgs' : room_msgs[:4],
        'topics': topics[:4], 
        'room_count': room_count,
        'page': page,
    }


    return render(req, "rooms/room-home.html", context )


def roomPage(req: HttpRequest, pk: str) -> HttpResponse:
    
    msg_mode = req.GET.get('msg_mode') if req.GET.get('msg_mode') is not None else 'view'
    msg_id = int(req.GET.get('msgid')) if req.GET.get('msgid') is not None else 0 # type: ignore
    msg_del = req.GET.get('msgdel') 
    
    room = get_object_or_404(Room, id=pk)
    msgs = room.message_set.all() # type: ignore
    for m in msgs:
        room.participants.add(m.user)
    
    participants = room.participants.all()

    if msg_del:
        msg = get_object_or_404(Message, id=int(msg_del))
        if msg.user == req.user:
            msg.delete()
            # Redirect to clear ?msg_del=id from the URL 
            return redirect('rooms:room-page', pk=room.id) # type: ignore
    
    if req.method == 'POST':
        if msg_mode == 'edit' and msg_id:
            msg = get_object_or_404(Message, id=msg_id)

            # Prevent other users from access msg
            if msg.user == req.user:
                new_msg = req.POST.get('body')
                if new_msg:
                    msg.body = new_msg # type: ignore
                    msg.save()

                # Redirect to clear ?msg_mode=edit from the URL and close the edit box
                return redirect('rooms:room-page', pk=room.id) # type: ignore
        else:
            body = req.POST.get('body')
            if body:
                msg = Message.objects.create(
                user = req.user,
                room = room,
                body = body
                )
                room.participants.add(req.user)
                return redirect('rooms:room-page', pk=room.id) # type: ignore

    return render(req, "rooms/room-page.html", {
        "discuss": room, 
        'msgs': msgs, 
        'participants': participants,
        'msg_mode': msg_mode,
        'msgid' : msg_id
        })


@login_required(login_url='rooms:login')
def createRoom(req: HttpRequest)->HttpResponse:
    topics = Topic.objects.all()
    form = RoomForm()

    if req.method == 'POST':
        topic_name = req.POST.get('topic')
        topic, created = Topic.objects.get_or_create(name=topic_name,)

        Room.objects.create(
            host=req.user,
            topic=topic,
            name=req.POST.get('name'),
            description=req.POST.get('description')
        )

        return redirect("rooms:room-home")

    return render(req, 'rooms/room-form.html', {
        'form': form, 
        'topics': topics
        })


@login_required(login_url='rooms:login')
def updateRoom(req: HttpRequest, pk: str)->HttpResponse:

    topics = Topic.objects.all()
    room = get_object_or_404(Room, id=pk)

    # Polulate the list with instance of model
    form = RoomForm(instance=room)

    if req.user != room.host :
        return HttpResponse("❌ ⚠️ You are not allowed 😤")

    if req.method == 'POST':
        # # Update the edited instance (remember to add 'instance')
        # form = RoomForm(req.POST, instance=current_room)
        # if form.is_valid: 
        #     form.save()
        topic_name = req.POST.get('topic')
        topic, created = Topic.objects.get_or_create(name=topic_name)

        room.name = req.POST.get('name')  # type: ignore
        room.topic = topic
        room.description = req.POST.get('description')
        room.save()

        return redirect("rooms:room-home")

    return render(req, 'rooms/room-form.html', {
        'form': form,
        'topics' : topics, 
        'room': room
        })


@login_required(login_url='rooms:login')
def deleteRoom(req, pk):
    room = get_object_or_404(Room, id=pk)
    if req.method == 'POST':
        room.delete()
        return redirect('rooms:room-home')
    return render(req, 'rooms/delete.html', {'room': room})


@login_required(login_url='rooms:login')
def deleteMsg(req, pk):
    msg = get_object_or_404(Message, id=pk)
    msg.delete()
    return redirect('rooms:room-home')


# =============== User profile Related functions ================= #

def userProfile(req, pk):

    page = 'profile'
    user = get_object_or_404(User, id=pk)
    user_rooms = user.room_set.all() # type: ignore
    room_msgs = user.message_set.all()  # type: ignore
    topics = Topic.objects.all()
    
    context = {
        'user': user,
        'room_discuss': user_rooms,
        'room_msgs' : room_msgs,
        'topics': topics,
        'page': page,
        'room_count': Room.objects.all().count()
    }
    return render(req, "rooms/profile.html", context)


@login_required(login_url='rooms:login')
def userEditProfile(req):

    user = req.user
    form = UserForm(instance=user)
   
    if req.method == 'POST':
        form = UserForm(req.POST, instance=user)
        if form.is_valid:
            form.save()
            return redirect('rooms:user-profile', user.id)
        else:
            print('UserForm NOT VALID')
    return render(req, 'rooms/edit-profile.html', {
        'form' : form
    })

def topicsPage (req):
    q = req.GET.get('q') if req.GET.get('q') != None else '' 
    room_count = Room.objects.all().count()
    topics =  Topic.objects.filter(name__icontains=q)

    return render(req, "rooms/topics.html", {'room_count':room_count, 'topics':topics})


def activitiesPage(req):
    room_msgs = Message.objects.all()
    return render(req, 'rooms/activities.html', {'room_msgs': room_msgs})

