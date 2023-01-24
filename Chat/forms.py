from django import forms


class ThreadForm(forms.Form):
    username_receiver = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'placeholder': 'Benutzername'}))


class MessageForm(forms.Form):
    message = forms.CharField(label='', max_length=1000, widget=forms.TextInput(attrs={'placeholder': 'Schreibe eine Nachricht'}))
