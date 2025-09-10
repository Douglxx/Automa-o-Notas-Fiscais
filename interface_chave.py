import tkinter as tk
from tkinter import ttk, messagebox


colors = {
    "dark1": "#37353E",
    "dark2": "#44444E",
    "accent": "#715A5A",
    "light": "#D3DAD9"
}

def obter_chave_acesso():
    """
    Função que exibe uma janela para o usuário digitar a chave de acesso
    Retorna: string com a chave digitada ou None se cancelado
    """
    chave = ""
    
    # Criar a janela principal
    root = tk.Tk()
    root.title("Consulta de Chave de Acesso - DF-e")
    root.geometry("500x350")
    root.configure(bg=colors["dark1"])
    root.resizable(False, False)

    # Centralizar a janela na tela
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")

    
    main_frame = tk.Frame(root, bg=colors["dark1"], padx=20, pady=20)
    main_frame.pack(expand=True, fill='both')

    # Título
    title_label = tk.Label(
        main_frame, 
        text="Consulta de Chave de Acesso DF-e",
        font=("Arial", 16, "bold"),
        fg=colors["light"],
        bg=colors["dark1"]
    )
    title_label.pack(pady=(0, 20))

  
    form_frame = tk.Frame(main_frame, bg=colors["dark2"], padx=20, pady=20, relief='raised', bd=2)
    form_frame.pack(pady=10, padx=10, fill='x')

   
    instruction_label = tk.Label(
        form_frame,
        text="Digite a chave de acesso da NF-e:",
        font=("Arial", 10),
        fg=colors["light"],
        bg=colors["dark2"],
        justify='left'
    )
    instruction_label.pack(anchor='w', pady=(0, 10))

    # Campo de entrada
    entry_chave = ttk.Entry(
        form_frame,
        font=("Arial", 12),
        width=50
    )
    entry_chave.pack(pady=5, padx=5, ipady=5)

    
    resultado = {"chave": None}

    # Botão de consulta
    def on_consultar():
        chave_digitada = entry_chave.get().strip()
        if chave_digitada:
            resultado["chave"] = chave_digitada
            root.destroy()
        else:
            messagebox.showwarning("Aviso", "Por favor, digite uma chave de acesso.")

    btn_consultar = tk.Button(
        form_frame,
        text="Realizar Consulta",
        command=on_consultar,
        bg=colors["accent"],
        fg=colors["light"],
        font=("Arial", 12, "bold"),
        relief='raised',
        bd=3,
        padx=20,
        pady=8,
        cursor='hand2'
    )
    btn_consultar.pack(pady=20)

    # Frame de informações
    info_frame = tk.Frame(main_frame, bg=colors["dark2"], padx=15, pady=15)
    info_frame.pack(pady=10, padx=10, fill='x')

    info_label = tk.Label(
        info_frame,
        text="• Este sistema abre automaticamente o site de consulta\n"
             "• Posicione o navegador para que a automação funcione corretamente\n"
             "• A chave deve conter 44 dígitos",
        font=("Arial", 9),
        fg=colors["light"],
        bg=colors["dark2"],
        justify='left'
    )
    info_label.pack(anchor='w')

   
    footer_label = tk.Label(
        main_frame,
        text="Sistema de automação para consulta DF-e © 2023",
        font=("Arial", 8),
        fg=colors["light"],
        bg=colors["dark1"]
    )
    footer_label.pack(side='bottom', pady=10)

   
    root.after(100, lambda: entry_chave.focus())
    
    
    root.protocol("WM_DELETE_WINDOW", root.destroy)
    
    # Iniciar a interface
    root.mainloop()
    
    return resultado["chave"]

