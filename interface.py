import customtkinter as ctk

ctk.set_appearance_mode('dark')

app = ctk.CTk()
app.title('sistema de login')
app.geometry('300x300')

campo_usuario = ctk.CTkLabel(app,text='Usuário:')
campo_usuario.pack(pady=10)

label_usuario = ctk.CTkEntry(app,placeholder_text='Digite seu Usuário')
label_usuario.pack(pady=10)

campo_senha = ctk.CTkLabel(app,text='Senha:')
campo_senha.pack(pady=10)

label_senha = ctk.CTkEntry(app,placeholder_text='Digite sua senha')
label_senha.pack(pady=10)

ctk.CTkButton(app,text='Login',command=validar_login)




app.mainloop()
