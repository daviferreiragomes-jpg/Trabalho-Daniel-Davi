import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import re

class Cliente:
    """Classe que representa um cliente do sistema"""
    
    def __init__(self, nome, cpf, email, telefone, endereco):
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.telefone = telefone
        self.endereco = endereco
        self.data_cadastro = datetime.now().strftime("%d/%m/%Y %H:%M")
    
    def __str__(self):
        return f"Nome: {self.nome} | CPF: {self.cpf} | Email: {self.email}"

class GerenciadorClientes:
    """Classe responsável por gerenciar os clientes"""
    
    def __init__(self):
        self.clientes = []
    
    def validar_cpf(self, cpf):
        """Valida formato básico do CPF (apenas números e 11 dígitos)"""
        cpf_numeros = re.sub(r'\D', '', cpf)
        return len(cpf_numeros) == 11
    
    def validar_email(self, email):
        """Valida formato básico do email"""
        padrao = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(padrao, email) is not None
    
    def cpf_existe(self, cpf):
        """Verifica se o CPF já está cadastrado"""
        cpf_numeros = re.sub(r'\D', '', cpf)
        for cliente in self.clientes:
            if re.sub(r'\D', '', cliente.cpf) == cpf_numeros:
                return True
        return False
    
    def adicionar_cliente(self, nome, cpf, email, telefone, endereco):
        """Adiciona um novo cliente ao sistema"""
        # Validações
        if not nome.strip():
            raise ValueError("Nome é obrigatório")
        
        if not self.validar_cpf(cpf):
            raise ValueError("CPF deve conter 11 dígitos")
        
        if self.cpf_existe(cpf):
            raise ValueError("CPF já cadastrado no sistema")
        
        if not self.validar_email(email):
            raise ValueError("Email inválido")
        
        if not telefone.strip():
            raise ValueError("Telefone é obrigatório")
        
        if not endereco.strip():
            raise ValueError("Endereço é obrigatório")
        
        # Criar e adicionar cliente
        cliente = Cliente(nome.strip(), cpf, email.strip(), telefone.strip(), endereco.strip())
        self.clientes.append(cliente)
        return cliente
    
    def listar_clientes(self):
        """Retorna lista de todos os clientes"""
        return self.clientes
    
    def remover_cliente_por_cpf(self, cpf):
        """Remove cliente pelo CPF"""
        cpf_numeros = re.sub(r'\D', '', cpf)
        for i, cliente in enumerate(self.clientes):
            if re.sub(r'\D', '', cliente.cpf) == cpf_numeros:
                cliente_removido = self.clientes.pop(i)
                return cliente_removido
        return None
    
    def buscar_cliente_por_cpf(self, cpf):
        """Busca cliente pelo CPF"""
        cpf_numeros = re.sub(r'\D', '', cpf)
        for cliente in self.clientes:
            if re.sub(r'\D', '', cliente.cpf) == cpf_numeros:
                return cliente
        return None

class InterfaceGrafica:
    """Classe responsável pela interface gráfica do sistema"""
    
    def __init__(self, root):
        self.root = root
        self.gerenciador = GerenciadorClientes()
        self.configurar_janela()
        self.criar_widgets()
        self.carregar_dados_exemplo()
    
    def configurar_janela(self):
        """Configura a janela principal"""
        self.root.title("Sistema de Cadastro de Clientes")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")
        
        # Centralizar janela na tela
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() - self.root.winfo_width()) // 2
        y = (self.root.winfo_screenheight() - self.root.winfo_height()) // 2
        self.root.geometry(f"+{x}+{y}")
    
    def criar_widgets(self):
        """Cria todos os elementos da interface"""
        # Título principal
        titulo = tk.Label(self.root, text="Sistema de Cadastro de Clientes", 
                         font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#2c3e50")
        titulo.pack(pady=20)
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Criar notebook (abas)
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill="both", expand=True)
        
        # Aba de cadastro
        self.criar_aba_cadastro()
        
        # Aba de listagem
        self.criar_aba_listagem()
        
        # Aba de remoção
        self.criar_aba_remocao()
    
    def criar_aba_cadastro(self):
        """Cria a aba de cadastro de clientes"""
        frame_cadastro = ttk.Frame(self.notebook)
        self.notebook.add(frame_cadastro, text="Cadastrar Cliente")
        
        # Frame para os campos
        campos_frame = tk.Frame(frame_cadastro, bg="white", relief="raised", bd=1)
        campos_frame.pack(fill="x", padx=20, pady=20)
        
        # Título da seção
        titulo_cadastro = tk.Label(campos_frame, text="Dados do Cliente", 
                                  font=("Arial", 14, "bold"), bg="white", fg="#34495e")
        titulo_cadastro.pack(pady=15)
        
        # Campos de entrada
        self.criar_campo(campos_frame, "Nome Completo:", "nome")
        self.criar_campo(campos_frame, "CPF (000.000.000-00):", "cpf")
        self.criar_campo(campos_frame, "Email:", "email")
        self.criar_campo(campos_frame, "Telefone:", "telefone")
        self.criar_campo(campos_frame, "Endereço:", "endereco")
        
        # Botões
        botoes_frame = tk.Frame(campos_frame, bg="white")
        botoes_frame.pack(pady=20)
        
        btn_cadastrar = tk.Button(botoes_frame, text="Cadastrar Cliente", 
                                 command=self.cadastrar_cliente,
                                 bg="#27ae60", fg="white", font=("Arial", 12, "bold"),
                                 padx=20, pady=8, cursor="hand2")
        btn_cadastrar.pack(side="left", padx=10)
        
        btn_limpar = tk.Button(botoes_frame, text="Limpar Campos", 
                              command=self.limpar_campos,
                              bg="#95a5a6", fg="white", font=("Arial", 12, "bold"),
                              padx=20, pady=8, cursor="hand2")
        btn_limpar.pack(side="left", padx=10)
    
    def criar_campo(self, parent, label_text, campo_nome):
        """Cria um campo de entrada com label"""
        frame_campo = tk.Frame(parent, bg="white")
        frame_campo.pack(fill="x", padx=20, pady=8)
        
        label = tk.Label(frame_campo, text=label_text, bg="white", 
                        font=("Arial", 10, "bold"), anchor="w")
        label.pack(fill="x")
        
        entry = tk.Entry(frame_campo, font=("Arial", 11), relief="solid", bd=1)
        entry.pack(fill="x", pady=(5, 0))
        
        # Armazenar referência do campo
        setattr(self, f"entry_{campo_nome}", entry)
    
    def criar_aba_listagem(self):
        """Cria a aba de listagem de clientes"""
        frame_listagem = ttk.Frame(self.notebook)
        self.notebook.add(frame_listagem, text="Lista de Clientes")
        
        # Título e botão de atualizar
        header_frame = tk.Frame(frame_listagem, bg="#f8f9fa")
        header_frame.pack(fill="x", padx=20, pady=15)
        
        titulo_lista = tk.Label(header_frame, text="Clientes Cadastrados", 
                               font=("Arial", 14, "bold"), bg="#f8f9fa", fg="#2c3e50")
        titulo_lista.pack(side="left")
        
        btn_atualizar = tk.Button(header_frame, text="Atualizar Lista", 
                                 command=self.atualizar_lista,
                                 bg="#3498db", fg="white", font=("Arial", 10, "bold"),
                                 cursor="hand2")
        btn_atualizar.pack(side="right")
        
        # Frame para a treeview
        tree_frame = tk.Frame(frame_listagem)
        tree_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Treeview para mostrar os clientes
        colunas = ("nome", "cpf", "email", "telefone", "data_cadastro")
        self.tree = ttk.Treeview(tree_frame, columns=colunas, show="headings", height=15)
        
        # Definir cabeçalhos
        self.tree.heading("nome", text="Nome")
        self.tree.heading("cpf", text="CPF")
        self.tree.heading("email", text="Email")
        self.tree.heading("telefone", text="Telefone")
        self.tree.heading("data_cadastro", text="Data Cadastro")
        
        # Definir larguras das colunas
        self.tree.column("nome", width=200)
        self.tree.column("cpf", width=120)
        self.tree.column("email", width=180)
        self.tree.column("telefone", width=120)
        self.tree.column("data_cadastro", width=130)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Posicionar elementos
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def criar_aba_remocao(self):
        """Cria a aba de remoção de clientes"""
        frame_remocao = ttk.Frame(self.notebook)
        self.notebook.add(frame_remocao, text="Remover Cliente")
        
        # Frame principal
        main_frame = tk.Frame(frame_remocao, bg="white", relief="raised", bd=1)
        main_frame.pack(fill="x", padx=20, pady=50)
        
        # Título
        titulo = tk.Label(main_frame, text="Remover Cliente por CPF", 
                         font=("Arial", 16, "bold"), bg="white", fg="#e74c3c")
        titulo.pack(pady=20)
        
        # Campo CPF
        cpf_frame = tk.Frame(main_frame, bg="white")
        cpf_frame.pack(pady=15)
        
        tk.Label(cpf_frame, text="Digite o CPF do cliente:", bg="white", 
                font=("Arial", 12)).pack(pady=(0, 10))
        
        self.entry_cpf_remover = tk.Entry(cpf_frame, font=("Arial", 14), 
                                         width=20, justify="center")
        self.entry_cpf_remover.pack(pady=5)
        
        # Botões
        botoes_frame = tk.Frame(main_frame, bg="white")
        botoes_frame.pack(pady=20)
        
        btn_buscar = tk.Button(botoes_frame, text="Buscar Cliente", 
                              command=self.buscar_cliente,
                              bg="#3498db", fg="white", font=("Arial", 11, "bold"),
                              padx=15, pady=8, cursor="hand2")
        btn_buscar.pack(side="left", padx=10)
        
        btn_remover = tk.Button(botoes_frame, text="Remover Cliente", 
                               command=self.remover_cliente,
                               bg="#e74c3c", fg="white", font=("Arial", 11, "bold"),
                               padx=15, pady=8, cursor="hand2")
        btn_remover.pack(side="left", padx=10)
        
        # Frame para mostrar dados do cliente encontrado
        self.info_frame = tk.Frame(main_frame, bg="white")
        self.info_frame.pack(fill="x", pady=20)
    
    def cadastrar_cliente(self):
        """Cadastra um novo cliente"""
        try:
            nome = self.entry_nome.get()
            cpf = self.entry_cpf.get()
            email = self.entry_email.get()
            telefone = self.entry_telefone.get()
            endereco = self.entry_endereco.get()
            
            cliente = self.gerenciador.adicionar_cliente(nome, cpf, email, telefone, endereco)
            
            messagebox.showinfo("Sucesso", f"Cliente {cliente.nome} cadastrado com sucesso!")
            self.limpar_campos()
            self.atualizar_lista()
            
        except ValueError as e:
            messagebox.showerror("Erro", str(e))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro inesperado: {str(e)}")
    
    def limpar_campos(self):
        """Limpa todos os campos de entrada"""
        self.entry_nome.delete(0, tk.END)
        self.entry_cpf.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_telefone.delete(0, tk.END)
        self.entry_endereco.delete(0, tk.END)
    
    def atualizar_lista(self):
        """Atualiza a lista de clientes na treeview"""
        # Limpar itens existentes
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Adicionar clientes
        for cliente in self.gerenciador.listar_clientes():
            self.tree.insert("", "end", values=(
                cliente.nome,
                cliente.cpf,
                cliente.email,
                cliente.telefone,
                cliente.data_cadastro
            ))
    
    def buscar_cliente(self):
        """Busca cliente por CPF para exibir informações"""
        cpf = self.entry_cpf_remover.get().strip()
        
        if not cpf:
            messagebox.showwarning("Atenção", "Digite um CPF para buscar")
            return
        
        # Limpar frame de informações
        for widget in self.info_frame.winfo_children():
            widget.destroy()
        
        cliente = self.gerenciador.buscar_cliente_por_cpf(cpf)
        
        if cliente:
            # Mostrar informações do cliente
            tk.Label(self.info_frame, text="Cliente Encontrado:", 
                    font=("Arial", 12, "bold"), bg="white", fg="#27ae60").pack(pady=(0, 10))
            
            info_text = f"""Nome: {cliente.nome}
CPF: {cliente.cpf}
Email: {cliente.email}
Telefone: {cliente.telefone}
Endereço: {cliente.endereco}
Data Cadastro: {cliente.data_cadastro}"""
            
            tk.Label(self.info_frame, text=info_text, bg="white", 
                    font=("Arial", 10), justify="left").pack()
        else:
            tk.Label(self.info_frame, text="Cliente não encontrado!", 
                    font=("Arial", 12, "bold"), bg="white", fg="#e74c3c").pack(pady=10)
    
    def remover_cliente(self):
        """Remove cliente por CPF"""
        cpf = self.entry_cpf_remover.get().strip()
        
        if not cpf:
            messagebox.showwarning("Atenção", "Digite um CPF para remover")
            return
        
        cliente = self.gerenciador.buscar_cliente_por_cpf(cpf)
        
        if not cliente:
            messagebox.showerror("Erro", "Cliente não encontrado!")
            return
        
        # Confirmação
        resposta = messagebox.askyesno("Confirmação", 
                                      f"Deseja realmente remover o cliente {cliente.nome}?")
        
        if resposta:
            cliente_removido = self.gerenciador.remover_cliente_por_cpf(cpf)
            if cliente_removido:
                messagebox.showinfo("Sucesso", f"Cliente {cliente_removido.nome} removido com sucesso!")
                self.entry_cpf_remover.delete(0, tk.END)
                # Limpar frame de informações
                for widget in self.info_frame.winfo_children():
                    widget.destroy()
                self.atualizar_lista()
    
    def carregar_dados_exemplo(self):
        """Carrega alguns dados de exemplo para demonstração"""
        try:
            exemplos = [
                ("João Silva", "123.456.789-00", "joao@email.com", "(11) 99999-1111", "Rua A, 123"),
                ("Maria Santos", "987.654.321-00", "maria@email.com", "(11) 88888-2222", "Av. B, 456"),
                ("Pedro Oliveira", "456.789.123-00", "pedro@email.com", "(11) 77777-3333", "Rua C, 789")
            ]
            
            for dados in exemplos:
                try:
                    self.gerenciador.adicionar_cliente(*dados)
                except:
                    pass  # Ignora erros para dados de exemplo
            
            self.atualizar_lista()
        except Exception:
            pass  # Ignora erros na carga de dados de exemplo

def main():
    """Função principal que inicia a aplicação"""
    root = tk.Tk()
    app = InterfaceGrafica(root)
    root.mainloop()

if __name__ == "__main__":
    main()