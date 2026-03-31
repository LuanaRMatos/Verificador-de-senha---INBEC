import tkinter as tk

#configurações janela
validador_de_senha = tk.Tk()
validador_de_senha.title ('Validador de Senha')
validador_de_senha.geometry('300x400')

#variaveis 
mensagem = tk.Label(validador_de_senha, text='Seja bem-vindo ao validador de senha\nInsira sua Senha no campo abaixo:')
mensagem.pack(pady=10)

campo_senha = tk.Entry(validador_de_senha)
campo_senha.pack(pady=10)

#configurações visuais / exibição de mensagens 
msg_tamanho = tk.Label(validador_de_senha, text="❌ Mínimo 8 caracteres")
msg_tamanho.pack()

msg_numero = tk.Label(validador_de_senha, text="❌ Pelo menos um número")
msg_numero.pack()

msg_maiuscula = tk.Label(validador_de_senha, text="❌ Pelo menos uma letra maiúscula")
msg_maiuscula.pack()

msg_cespecial = tk.Label(validador_de_senha, text="❌ Pelo menos um caractere especial")
msg_cespecial.pack()

msg_espaco = tk.Label(validador_de_senha, text="❌ Não conter espaços")
msg_espaco.pack()

msg_geral = tk.Label (validador_de_senha, text='')
msg_geral.pack(pady=10)

#verificação dos requisitos da senha 
def verificacao (event):
    senha_digitada = campo_senha.get()
      
    tem_maiuscula = False
    tem_numero = False
    tem_especial = False
    tem_espaco = False
    
    
    for char in senha_digitada: 
        if char.isupper():
            tem_maiuscula = True 
        if char.isdigit():
            tem_numero = True
        if not char.isalnum() and not char.isspace():
            tem_especial = True
        if char.isspace():
            tem_espaco = True
            
#atualização label 
            
    if len(senha_digitada)>=8: 
        msg_tamanho.config(text='✓ Mínimo 8 caracteres', fg='green')
    else:
        msg_tamanho.config(text='❌ Mínimo 8 caracteres', fg='red')
    if tem_numero: 
        msg_numero.config(text='✓ Pelo menos um número', fg='green')
    else: 
        msg_numero.config(text='❌ Pelo menos um número', fg='red')
    if tem_especial:
        msg_cespecial.config(text='✓ Pelo menos um caractere especial',fg='green')
    else: 
        msg_cespecial.config(text='❌ Pelo menos um caractere especial',fg='red')
    if tem_maiuscula:
        msg_maiuscula.config(text='✓ Pelo menos uma letra maiúscula',fg='green')
    else: 
        msg_maiuscula.config(text="❌ Pelo menos uma letra maiúscula",fg='red')
    if tem_espaco: 
        msg_espaco.config(text='❌ Não conter espaços', fg='red')
    else: 
        msg_espaco.config(text="✓ Não conter espaços", fg='green')
        
        
                    
    if not tem_maiuscula:
           return False
    if not tem_numero:
           return False
    if not tem_especial:
           return False
    if tem_espaco: 
        return False
    return True
    if len(senha_digitada)<8:
     return False 
    
campo_senha.bind('<KeyRelease>', verificacao) 

#criando uma nova janela com o resultado
#def abrir_nova_janela():
#   nova_janela = tk.Toplevel(validador_de_senha)
#    nova_janela.title('Resultado')
#   nova_janela.geometry('300x400')


#definindo ação do botão de confirmação
def acao_botao ():
    senha_valida = verificacao (event=None)
    if senha_valida:
        msg_geral.config(text='Senha válida, senha criada com sucesso',fg='green')
    else: 
        msg_geral.config(text='Senha inválida, tente novamente',fg='red')



botao_de_envio = tk.Button(validador_de_senha,text="Confirmar",command=acao_botao)
botao_de_envio.pack(pady=10)

validador_de_senha.mainloop()