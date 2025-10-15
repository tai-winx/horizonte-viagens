# Importar a bilbioteca que gerencia a janela no sistema operacional
import sys

# Importar o drive do comunicação com o banco de dados Mysql
import mysql.connector


# Vamos importar algumas bilbiotecas do PyQT para construir a janela com seus
# respectivos controles, tais como: botões, texto e caixas de entrada

# QApplication -> Interação com o sistema Operacional
# QWidget -> Construção da janela propriamente dita
# QLineEdit -> Caica para digitar dados do cliente
# QLabel -> Caixa de texto para exibir textos
# QpushButton -> Botão para clicar
# QVBoxLayout -> Layout vertical

from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QLabel, QPushButton, QVBoxLayout

# Criar uma classe que representa a construção da janela
# ela terá o mesmo nome do arquivo.
# Esta classe herda todas propriedades da biblioteca QWidget, que é a representação
# da estrutura da janela.
class Cadastro_Cliente(QWidget):
    def __init__(self):
        super().__init__()
        # Definir um título para nossa janela
        self.setWindowTitle("Cadastro Clientes")
        # Definir o tamanho da janela
        self.setGeometry(700,350,500,400)
        self.setStyleSheet
       
        # Definir o Layout Vertical para os componentes
        layout = QVBoxLayout()
    

        # Para deixar nosso layout e controles mais bonitos, iremos
        # aplicar formatação utilizando os comandos de CSS.
        # CSS -> Cascade Style Sheet
        # Cascade(cascata) | Style(Estilo) | Sheet(Folha)
        # Folha de formatação em cascata

        label_nome = QLabel("Nome Completo:")
        label_nome.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        self.edit_nome = QLineEdit()
        self.edit_nome.setStyleSheet("QLineEdit{font-size:15pt; padding:10px}")
        # Adicionar a label e a edit no layout
        layout.addWidget(label_nome)
        layout.addWidget(self.edit_nome)


        label_email = QLabel("Email:")
        label_email.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        self.edit_email= QLineEdit()
        self.edit_email.setStyleSheet("QLineEdit{font-size:15pt; padding:10px}")
        layout.addWidget(label_email)
        layout.addWidget(self.edit_email)
        

        label_telefone = QLabel("Telefone:")
        label_telefone.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        self.edit_telefone= QLineEdit()
        self.edit_telefone.setStyleSheet("QLineEdit{font-size:15pt; padding:10px}")
        layout.addWidget(label_telefone)
        layout.addWidget(self.edit_telefone)


        label_cpf = QLabel("CPF:")
        label_cpf.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        self.edit_cpf= QLineEdit()
        self.edit_cpf.setStyleSheet("QLineEdit{font-size:15pt; padding:10px}")
        layout.addWidget(label_cpf)
        layout.addWidget(self.edit_cpf)

        botao_cadastro = QPushButton("Cadastrar")
        botao_cadastro.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        botao_cadastro.clicked.connect(self.salvar)

        layout.addWidget(botao_cadastro)

        self.label_area = QLabel()
        self.label_area.setStyleSheet("QLabel{font-size:15pt; background-color:;}")
        self.label_area.setFixedHeight(100)
        layout.addWidget(self.label_area)

        # adicionar o layout a tela
        self.setLayout(layout)

    def salvar(self):
        # Estabelecer a conexão com o banco de dados mysql
        # Vamos criar uma variável que irá representar o banco
        # de dados na aplicação
        con = mysql.connector.connect(
            host="127.0.0.1",
            port="3308",
            user="root",
            password="123@senac",
            database="horizonte_viagens"
        )
        # Para navegar no banco de dados e entre as tabelas, criaremos
        # um cursor
        cursor = con.cursor()
        # Vamos executar o comando de cadastro(inserção) dos dados dos
        # clientes na tabela clientes
        cursor.execute("insert into clientes(nome,email,telefone,cpf)values('"+self.edit_nome.text()+"','"+self.edit_email.text()+"','"+self.edit_telefone.text()+"','"+self.edit_cpf.text()+"')")
        # confirmar a execução do
        # comando de cadastro
        con.commit()
        con.close()
        self.label_area.setText("Cliente cadastrado")
        # Limpar as caixas de texto
        self.edit_nome.setText("")
        self.edit_email.setText("")
        self.edit_telefone.setText("")
        self.edit_cpf.setText("")



#app = QApplication(sys.argv)
#janela = Cadastro_Cliente()
#janela.show()
#app.exec()
