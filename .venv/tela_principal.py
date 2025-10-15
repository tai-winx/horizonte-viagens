import sys
import mysql.connector
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtWidgets import QApplication, QWidget, QMainWindow, QLabel, QVBoxLayout, QHBoxLayout, QPushButton,  QLineEdit, QMessageBox, QMainWindow
# Importar o comando das janelas
from cadastro_cliente import Cadastro_Cliente
from cadastro_destino import Cadastro_Destino
from cadastro_hospedagem import Cadastro_Hospedagem
from cadastro_pacote import Cadastro_Pacote
from cadastro_transporte import Cadastro_Transporte
from cadastro_venda import Cadastro_Venda
from cadastro_itens_pacote import Cadastro_Itens_Pacote
from cadastro_itens_vendas import Cadastro_Itens_Vendas

# Importar o drive do comunicação com o banco de dados Mysql




class TelaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gerenciador")
        self.setFixedSize(1000,900)

        #adicionar icone a nossa janela
        self.setWindowIcon(QIcon(".venv/icone.png"))

        #layout verticakl para dividir a tela em duas
        v_layout = QVBoxLayout ()

        # Nossa janela principal precisa de i, herencioadpsde lyount interno, onde as outas janelas erão abrir
        self.interno = QWidget()
        # Criar a area superios que ficará com a imagem
        self.superior_label = QLabel()
        self.superior_label.setPixmap(QPixmap('.venv/tela.jpg')) 
        self.superior_label.setFixedHeight(400)
        self.superior_label.setScaledContents(True)

        # Criar a area inferior que ficará com os botoes
        self.inferior_label = QLabel()
        self.inferior_label.setStyleSheet("QLabel{background-color:}")
        self.inferior_label.setFixedHeight(400)

        #Organizar o layout dos botoes
        h_layout = QHBoxLayout()

        self.botao_cliente = QPushButton("Cliente")
        self.botao_cliente.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.botao_destino = QPushButton("Destino")
        self.botao_destino.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.botao_hospedagem = QPushButton("Hospedagem")
        self.botao_hospedagem.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.botao_pacote = QPushButton("Pacote")
        self.botao_pacote.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.botao_transporte = QPushButton("Transporte")
        self.botao_transporte.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.botao_venda=QPushButton("Venda")
        self.botao_venda.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.botao_itens_pacote=QPushButton("Itens Pacote")
        self.botao_itens_pacote.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.botao_itens_vendas=QPushButton("Itens Venda")
        self.botao_itens_vendas.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")


         # Chamar as funções para abrir as janelas correspondentes
        self.botao_cliente.clicked.connect(self.abrir_tela_cliente)
        self.botao_destino.clicked.connect(self.abrir_tela_destino)
        self.botao_hospedagem.clicked.connect(self.abrir_tela_hospedagem)
        self.botao_pacote.clicked.connect(self.abrir_tela_pacote)  
        self.botao_transporte.clicked.connect(self.abrir_tela_transporte)
        self.botao_venda.clicked.connect(self.abrir_tela_venda)
        self.botao_itens_pacote.clicked.connect(self.abrir_tela_itens_pacote)
        self.botao_itens_vendas.clicked.connect(self.abrir_tela_itens_vendas)


        # Adicionar os botões ao layout horizontal
        h_layout.addWidget(self.botao_cliente)
        h_layout.addWidget(self.botao_destino)
        h_layout.addWidget(self.botao_hospedagem)
        h_layout.addWidget(self.botao_pacote)
        h_layout.addWidget(self.botao_transporte)
        h_layout.addWidget(self.botao_venda)
        h_layout.addWidget(self.botao_itens_pacote)
        h_layout.addWidget(self.botao_itens_vendas)

        # Adicionar o layout de botões ao widget inferior
        self.inferior_label.setLayout(h_layout)

        # Adicionar partes ao layout principal
        v_layout.addWidget(self.superior_label)
        v_layout.addWidget(self.inferior_label)

        self.interno.setLayout(v_layout)
        self.setCentralWidget(self.interno)

    def abrir_tela_cliente(self):
        print ("Abrir tela Cliente")
        self.janela = Cadastro_Cliente()
        self.janela.show()

    def abrir_tela_destino(self):
        print ("Abrir tela Destino")
        self.janela = Cadastro_Destino()
        self.janela.show()     

    def abrir_tela_hospedagem(self):
        print ("Abrir tela Hospedagem")
        self.janela = Cadastro_Hospedagem()
        self.janela.show() 

    def abrir_tela_pacote(self):
        print ("Abrir tela Pacote")
        self.janela = Cadastro_Pacote()
        self.janela.show() 

    def abrir_tela_transporte(self):
        print ("Abrir tela Transporte")
        self.janela = Cadastro_Transporte()
        self.janela.show() 

    def abrir_tela_venda(self):
        print ("Abrir tela Venda")
        self.janela = Cadastro_Venda()
        self.janela.show() 

    def abrir_tela_itens_pacote(self):
        print ("Abrir tela itens pacote")
        self.janela = Cadastro_Itens_Pacote()
        self.janela.show()

    def abrir_tela_itens_vendas(self):
        print ("Abrir tela itens vendas")
        self.janela = Cadastro_Itens_Vendas()
        self.janela.show()  
               
    def salvar(self):
        con = mysql.connector.connect(
            host="127.0.0.1",
            port="3308",
            user="root",
            password="123@senac",
            database="horizonte_viagens"
        )          




app = QApplication(sys.argv)
janela = TelaPrincipal()
janela.show()
app.exec()


