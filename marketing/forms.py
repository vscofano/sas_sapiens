from django import forms
from .models import TestePerfil, QuestaoTeste, AlternativaQuestao

class LeadRespostaForm(forms.Form):
    def __init__(self,*args,**kwargs):
        teste_id = kwargs.pop('teste_id',None)
        super().__init__(*args, **kwargs)

        # Campos básicos
        self.fields['nome'] = forms.CharField(label='Nome', max_length=200)
        self.fields['email'] = forms.EmailField(label='Email')

        if teste_id:
            teste = TestePerfil.objects.get(id=teste_id)
            perguntas = QuestaoTeste.objects.filter(teste=teste)

            #adcionando campos ao formulario

        for i, pergunta in enumerate(perguntas):
            alternativas = AlternativaQuestao.objects.filter(questao=pergunta)
            opcoes = [(alt.id, alt.texto) for alt in alternativas]
            self.fields[f'resposta_{pergunta.id}'] = forms.ChoiceField(
                label=pergunta.texto,
                choices=opcoes,
                widget=forms.RadioSelect
            )
