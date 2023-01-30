from django.db.models import Q
from django.shortcuts import render, redirect
from django.views import View
from Chat.forms import ThreadForm, MessageForm
from Chat.models import ThreadModel, MessageModel
from Useradmin.models import MyUser

# @author: Maren Krumbein

# Maren
# View zum Erstellen eines Threads (=Chatverlauf) zwischen zwei Usern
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

        # versuche Thread zu erstellen; wenn Exception passiert, gehe zurück zu create-thread Formular
        try:
            receiver = MyUser.objects.get(username=username)

            # überprüfe, ob es den Thread zwischen den spezifizierten Usern schon gibt; wenn ja, leite zu diesem weiter
            if ThreadModel.objects.filter(user=request.user, receiver=receiver).exists():
                thread = ThreadModel.objects.filter(user=request.user, receiver=receiver)[0]
                return redirect('thread', pk=thread.pk)

            # wenn nicht, erstelle neuen Thread mit den spezifizierten Usern und leite zu diesem weiter
            if form.is_valid():
                sender_thread = ThreadModel(user=request.user, receiver=receiver)
                sender_thread.save()
                thread_pk = sender_thread.pk
                return redirect('thread', pk=thread_pk)

        except:
            return redirect('create-thread')

# Maren
# View zum Darstellen der Threads (Chatverläufe mit anderen Usern) eines Users --> dessen Inbox
class ListThreads(View):
    def get(self, request, *args, **kwargs):
        # Filtere Threads nach dem im request übergebenen User
        threads = ThreadModel.objects.filter(Q(user=request.user) | Q(receiver=request.user))
        last_messages = dict()

        # stelle letzte gesendete Nachrichten in der Inbox als Vorschau dar
        for thread in threads:
            thread_pk = thread.pk
            message_list = MessageModel.objects.filter(thread__pk__contains=thread_pk)
            # wenn es noch keine Messages gibt, wird eine leere Nachricht (body='') erstellt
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

# Laura
# View zum Erstellen neuer Nachrichten im Thread mit der übergebenen ID (pk)
class CreateMessage(View):
    def post(self, request, pk, *args, **kwargs):
        thread = ThreadModel.objects.get(pk=pk)

        # Zuordnung der Rollen des Users aus dem request als Sender oder Empfänger der Nachricht
        if thread.receiver == request.user:
            receiver = thread.user
        else:
            receiver = thread.receiver

        message = MessageModel(
            thread=thread,
            sender_user=request.user,
            receiver_user=receiver,
            body=request.POST.get('message')
            )
        message.save()
        return redirect('thread', pk=pk)

# Sandra
# View, der einen einzelnen Thread zwischen zwei Usern darstellt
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
