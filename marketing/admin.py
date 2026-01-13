from django.contrib import admin
from .models import Avatar,QuestaoTeste,TestePerfil,Lead,SellFunnel,Lead,AlternativaQuestao


class SellFunnelAdmin(admin.ModelAdmin):
    list_display = ('name','created_at','updated_at')
    list_display_links = ('name',)
    list_per_page = 50
    ordering = ['-created_at']
    search_fields = ['name','quizz','funnel_articles']
    exclude = ('created_at','update_at',)
    prepopulated_fields = {'slug':('name',)} 

class AvatarAdmin(admin.ModelAdmin):
    list_display = ('nome','sexo','faixa_etaria','classe_social','piramide_maslow','created_at')
    list_per_page = 10
    exclude = ('created_at','update_at',)

class LeadAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'teste','funil', 'status', 'created_at')
    readonly_fields = ('teste','funil',)


class AlternativaQuestaoAdmin(admin.ModelAdmin):
    list_display = ('questao','categoria','classificacao','texto')
    ordering = ['-questao']

class QuestaoTesteInline(admin.TabularInline):
    model = QuestaoTeste
    extra = 1  # quantas questões vazias aparecem para adicionar
    fields = ('tipo', 'texto')  # quais campos mostrar
    show_change_link = True

class AlternativaInline(admin.TabularInline):
    model = AlternativaQuestao
    extra = 3
    fields = ('categoria','classificacao','texto')

class QuestaoTesteAdmin(admin.ModelAdmin):
    list_display = ('tipo','texto','teste')
    ordering = ['-teste']
    search_fields = ['tipo','teste','texto']    
    inlines = [AlternativaInline]

class TestePerfilAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    prepopulated_fields = {'slug':('nome',)}
    inlines = [QuestaoTesteInline]




admin.site.register(SellFunnel,SellFunnelAdmin)
admin.site.register(Avatar,AvatarAdmin)
admin.site.register(Lead,LeadAdmin)
admin.site.register(QuestaoTeste,QuestaoTesteAdmin)
admin.site.register(AlternativaQuestao,AlternativaQuestaoAdmin)
admin.site.register(TestePerfil,TestePerfilAdmin)