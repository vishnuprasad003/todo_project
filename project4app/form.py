from django import forms

from project4app.models import To_Do


class todo_form(forms.ModelForm):

    class Meta:
        model=To_Do
        fields="__all__"