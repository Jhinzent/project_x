from django.db.models import Q
from django.shortcuts import render, redirect
from django.views import View
from Chat.forms import ThreadForm, MessageForm
from Chat.models import ThreadModel, MessageModel
from Useradmin.models import MyUser


class CreateThread(View):
    def get(self, request, *args, **kwargs):
        form = ThreadForm()
        context = {
            'form': form
        }
        return render(request, 'create-thread.html', context)

    def post(self, request, *args, **kwargs):
        form = ThreadForm(request.POST)
        username = request.POST.get('username_receiver')
        print('username from POST: ', username)
        try:
            print('in try block')
            receiver = MyUser.objects.get(username=username)
            print('receiver: ', receiver)
            if ThreadModel.objects.filter(user=request.user, receiver=receiver).exists():
                thread = ThreadModel.objects.filter(user=request.user, receiver=receiver)[0]
                return redirect('thread', pk=thread.pk)

            if form.is_valid():
                sender_thread = ThreadModel(user=request.user, receiver=receiver)
                sender_thread.save()
                thread_pk = sender_thread.pk
                return redirect('thread', pk=thread_pk)

        except:
            return redirect('create-thread')


class ListThreads(View):
    def get(self, request, *args, **kwargs):
        threads = ThreadModel.objects.filter(Q(user=request.user) | Q(receiver=request.user))
        last_messages = dict()
        for thread in threads:
            thread_pk = thread.pk
            message_list = MessageModel.objects.filter(thread__pk__contains=thread_pk)
            if message_list.last() is None:
                tmp_message = MessageModel(
                         thread=thread,
                         sender_user=request.user,
                         receiver_user=thread.receiver,
                         body="")
                tmp_message.save()
                last_message = tmp_message.body
            else:
                last_message = message_list.last().body
                if len(last_message) > 100:
                    last_message = last_message[0:100] + "..."

            last_messages[thread_pk] = last_message
            #last_message = MessageModel(
            #     thread=thread,
            #     sender_user=request.user,
            #     receiver_user=thread.receiver,
            #     body="")
            #
            # message_list = MessageModel.objects.filter(thread__pk__contains=thread_pk)
            #
            # for message in message_list:
            #     if not message:
            #         print('no message')
            #         last_message.save()
            #         last_message = last_message.body
            #
            #     else:
            #         last_message = message_list.last().body
            #         if len(last_message) > 100:
            #             last_message = last_message[0:100] + "..."
            #
            # last_messages[thread_pk] = last_message

        context = {
            'threads': threads,
            'last_messages': last_messages
        }
        return render(request, 'inbox.html', context)


class CreateMessage(View):
    def post(self, request, pk, *args, **kwargs):
        thread = ThreadModel.objects.get(pk=pk)
        if thread.receiver == request.user:
            receiver = thread.user
            print('receiver request.user: ', receiver)
        else:
            receiver = thread.receiver
            print('receiver thread.receiver: ', receiver)
        message = MessageModel(
            thread=thread,
            sender_user=request.user,
            receiver_user=receiver,
            body=request.POST.get('message')
            )
        message.save()
        return redirect('thread', pk=pk)


class ThreadView(View):
    def get(self, request, pk, *args, **kwargs):
        form = MessageForm()
        thread = ThreadModel.objects.get(pk=pk)
        message_list = MessageModel.objects.filter(thread__pk__contains=pk)
        context = {
            'thread': thread,
            'form': form,
            'message_list': message_list
        }
        return render(request, 'thread.html', context)