import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import os
import grpc

from client_core import FileManagerClient

class FileClientGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Cliente gRPC Multi-Usuário")
        self.root.geometry("600x600")
        
        self.core = FileManagerClient()
        self.setup_ui()

    def setup_ui(self):
        frame_login = ttk.LabelFrame(self.root, text="Identificação", padding=10)
        frame_login.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_login, text="Seu Nome:").pack(side="left")
        
        self.entry_name = ttk.Entry(frame_login)
        self.entry_name.pack(side="left", padx=5)
        self.entry_name.insert(0, "Usuario1") 

        self.btn_connect = ttk.Button(frame_login, text="Entrar e Conectar", command=self.action_connect)
        self.btn_connect.pack(side="left", padx=5)

        self.lbl_status = ttk.Label(frame_login, text="Desconectado", foreground="red")
        self.lbl_status.pack(side="right")

        self.frame_main = ttk.Frame(self.root)
        self.frame_main.pack(fill="both", expand=True, padx=10, pady=5)

        frame_list = ttk.LabelFrame(self.frame_main, text="Arquivos Remotos")
        frame_list.pack(side="left", fill="both", expand=True)
        
        self.listbox = tk.Listbox(frame_list)
        self.listbox.pack(side="left", fill="both", expand=True)

        frame_btns = ttk.Frame(self.frame_main)
        frame_btns.pack(side="right", fill="y", padx=5)
        
        self.btn_list = ttk.Button(frame_btns, text="Atualizar", command=self.action_list, state="disabled")
        self.btn_list.pack(fill="x", pady=2)
        
        self.btn_down = ttk.Button(frame_btns, text="Baixar", command=self.thread_download, state="disabled")
        self.btn_down.pack(fill="x", pady=2)
        
        self.btn_up = ttk.Button(frame_btns, text="Upload", command=self.thread_upload, state="disabled")
        self.btn_up.pack(fill="x", pady=2)

        self.txt_log = scrolledtext.ScrolledText(self.root, height=8, state='disabled', bg="#f0f0f0")
        self.txt_log.pack(fill="x", padx=10, pady=5)

    def log(self, msg):
        self.txt_log.config(state='normal')
        self.txt_log.insert(tk.END, f"> {msg}\n")
        self.txt_log.see(tk.END)
        self.txt_log.config(state='disabled')

    def action_connect(self):
        name = self.entry_name.get().strip()
        if not name:
            messagebox.showwarning("Aviso", "Digite um nome de usuário.")
            return

        try:
            self.core.configure_client(name)
            self.log(f"Pasta de download definida: {self.core.download_dir}")

            self.core.connect()

            self.lbl_status.config(text=f"Conectado como: {name}", foreground="green")
            self.btn_connect.config(state="disabled")
            self.entry_name.config(state="disabled")
            
            self.btn_list.config(state="normal")
            self.btn_down.config(state="normal")
            self.btn_up.config(state="normal")
            
            self.action_list()

        except Exception as e:
            self.log(f"Erro de conexão: {e}")
            messagebox.showerror("Erro", str(e))

    def action_list(self):
        self.listbox.delete(0, tk.END)
        try:
            files = self.core.list_files()
            for f in files:
                self.listbox.insert(tk.END, f"{f.name}")
        except Exception as e:
            self.log(f"Erro ao listar: {e}")

    def thread_upload(self):
        path = filedialog.askopenfilename()
        if path:
            threading.Thread(target=self._upload, args=(path,), daemon=True).start()

    def _upload(self, path):
        self.log(f"Enviando {os.path.basename(path)}...")
        try:
            res = self.core.upload_file(path)
            self.log(f"Upload: {res.message}")
            self.root.after(0, self.action_list)
        except Exception as e:
            self.log(f"Erro Upload: {e}")

    def thread_download(self):
        sel = self.listbox.curselection()
        if not sel: return
        fname = self.listbox.get(sel[0])
        threading.Thread(target=self._download, args=(fname,), daemon=True).start()

    def _download(self, fname):
        self.log(f"Baixando {fname}...")
        try:
            path = self.core.download_file(fname)
            self.log(f"Salvo em: {path}")
            messagebox.showinfo("Sucesso", f"Arquivo salvo em:\n{path}")
        except Exception as e:
            self.log(f"Erro Download: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = FileClientGUI(root)
    root.mainloop()