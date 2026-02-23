import os
import time
import tkinter as tk
from tkinter import ttk, messagebox
import threading


class TimerDesligamento:
    def __init__(self, root):
        self.root = root
        self.root.title("Timer de Desligamento do PC")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        # Variáveis
        self.segundos_restantes = 0
        self.timer_ativo = False
        self.thread_timer = None
        
        # Configurar estilo
        style = ttk.Style()
        style.theme_use('clam')
        
        # Frame principal
        main_frame = ttk.Frame(root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Título
        title_label = tk.Label(
            main_frame,
            text="Timer de Desligamento",
            font=("Arial", 20, "bold"),
            fg="#2c3e50"
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 30))
        
        # Frame de entrada
        input_frame = ttk.LabelFrame(main_frame, text="Configuração do Timer", padding="15")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Horas
        ttk.Label(input_frame, text="Horas:", font=("Arial", 11)).grid(row=0, column=0, padx=(0, 10), pady=5, sticky=tk.W)
        self.horas_var = tk.StringVar(value="0")
        horas_spinbox = ttk.Spinbox(
            input_frame,
            from_=0,
            to=23,
            textvariable=self.horas_var,
            width=10,
            font=("Arial", 11)
        )
        horas_spinbox.grid(row=0, column=1, padx=(0, 20), pady=5)
        
        # Minutos
        ttk.Label(input_frame, text="Minutos:", font=("Arial", 11)).grid(row=0, column=2, padx=(0, 10), pady=5, sticky=tk.W)
        self.minutos_var = tk.StringVar(value="0")
        minutos_spinbox = ttk.Spinbox(
            input_frame,
            from_=0,
            to=59,
            textvariable=self.minutos_var,
            width=10,
            font=("Arial", 11)
        )
        minutos_spinbox.grid(row=0, column=3, pady=5)
        
        # Display do timer
        display_frame = ttk.Frame(main_frame)
        display_frame.grid(row=2, column=0, columnspan=2, pady=(0, 20))
        
        self.display_label = tk.Label(
            display_frame,
            text="00:00:00",
            font=("Courier New", 48, "bold"),
            fg="#3498db",
            bg="#ecf0f1",
            width=12,
            relief=tk.RAISED,
            borderwidth=2
        )
        self.display_label.pack(pady=10)
        
        self.status_label = tk.Label(
            display_frame,
            text="Timer não iniciado",
            font=("Arial", 12),
            fg="#7f8c8d"
        )
        self.status_label.pack()
        
        # Frame de botões
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=(10, 0))
        
        # Botão Iniciar
        self.iniciar_btn = tk.Button(
            button_frame,
            text="▶ Iniciar Timer",
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            activebackground="#229954",
            activeforeground="white",
            relief=tk.RAISED,
            borderwidth=2,
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.iniciar_timer
        )
        self.iniciar_btn.grid(row=0, column=0, padx=10)
        
        # Botão Cancelar
        self.cancelar_btn = tk.Button(
            button_frame,
            text="✕ Cancelar Desligamento",
            font=("Arial", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            relief=tk.RAISED,
            borderwidth=2,
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.cancelar_desligamento,
            state=tk.DISABLED
        )
        self.cancelar_btn.grid(row=0, column=1, padx=10)
        
        # Atualizar display periodicamente
        self.atualizar_display()
        
    def iniciar_timer(self):
        try:
            horas = int(self.horas_var.get())
            minutos = int(self.minutos_var.get())
            
            if horas == 0 and minutos == 0:
                messagebox.showwarning(
                    "Aviso",
                    "Por favor, defina um tempo maior que zero!"
                )
                return
            
            if horas < 0 or minutos < 0 or minutos > 59:
                messagebox.showerror(
                    "Erro",
                    "Valores inválidos! Horas: 0-23, Minutos: 0-59"
                )
                return
            
            self.segundos_restantes = horas * 3600 + minutos * 60
            self.timer_ativo = True
            
            # Atualizar interface
            self.iniciar_btn.config(state=tk.DISABLED)
            self.cancelar_btn.config(state=tk.NORMAL)
            self.status_label.config(
                text=f"PC será desligado em {horas}h {minutos}min",
                fg="#e74c3c"
            )
            
            # Iniciar thread do timer
            if self.thread_timer is None or not self.thread_timer.is_alive():
                self.thread_timer = threading.Thread(target=self.contagem_regressiva, daemon=True)
                self.thread_timer.start()
                
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira apenas números!")
    
    def contagem_regressiva(self):
        while self.segundos_restantes > 0 and self.timer_ativo:
            time.sleep(1)
            if self.timer_ativo:
                self.segundos_restantes -= 1
        
        if self.segundos_restantes <= 0 and self.timer_ativo:
            # Desligar o PC
            self.timer_ativo = False
            self.root.after(0, self.desligar_pc)
    
    def atualizar_display(self):
        if self.segundos_restantes > 0:
            h = self.segundos_restantes // 3600
            m = (self.segundos_restantes % 3600) // 60
            s = self.segundos_restantes % 60
            
            tempo_str = f"{h:02d}:{m:02d}:{s:02d}"
            self.display_label.config(text=tempo_str)
            
            # Mudar cor conforme o tempo diminui
            if self.segundos_restantes <= 60:
                self.display_label.config(fg="#e74c3c")  # Vermelho
            elif self.segundos_restantes <= 300:
                self.display_label.config(fg="#f39c12")  # Laranja
            else:
                self.display_label.config(fg="#3498db")  # Azul
        
        # Agendar próxima atualização
        self.root.after(100, self.atualizar_display)
    
    def cancelar_desligamento(self):
        resposta = messagebox.askyesno(
            "Cancelar Desligamento",
            "Deseja realmente cancelar o desligamento agendado?"
        )
        
        if resposta:
            self.timer_ativo = False
            self.segundos_restantes = 0
            
            # Cancelar desligamento do Windows
            os.system("shutdown /a")
            
            # Resetar interface
            self.display_label.config(text="00:00:00", fg="#3498db")
            self.status_label.config(text="Timer cancelado", fg="#95a5a6")
            self.iniciar_btn.config(state=tk.NORMAL)
            self.cancelar_btn.config(state=tk.DISABLED)
    
    def desligar_pc(self):
        # Resetar interface antes de desligar
        self.display_label.config(text="00:00:00", fg="#e74c3c")
        self.status_label.config(text="Desligando o PC em 1 segundo...", fg="#e74c3c")
        
        # Forçar atualização da interface
        self.root.update()
        
        # Desligar o PC automaticamente sem popup bloqueante
        os.system("shutdown /s /t 1")


def main():
    root = tk.Tk()
    app = TimerDesligamento(root)
    root.mainloop()


if __name__ == "__main__":
    main()


