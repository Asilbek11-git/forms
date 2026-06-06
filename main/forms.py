from django import forms


class KursArizaForm(forms.Form):
    YONALISH_CHOICES = [("backend", "Backend"),("frontend", "Frontend"),("dizayn", "Dizayn"),]
    toliq_ism = forms.CharField(max_length=100,label="To'liq ism")
    telefon = forms.CharField(max_length=20,help_text="Masalan: +998901234567")
    yosh = forms.IntegerField()
    yonalish = forms.ChoiceField(choices=YONALISH_CHOICES)
    tajriba_bor = forms.BooleanField(required=False)
    qoshimcha = forms.CharField(widget=forms.Textarea,required=False)