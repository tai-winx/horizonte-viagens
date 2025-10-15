import sys
import mysql.connector
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
# Biblioteca para trabalhar com imagens
from PyQt5.QtGui import QPixmap

class Cadastro_Destino(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cadastro de Destinos")
        self.setGeometry(200,300,400,400)
        self.setFixedSize(400,600)
        # Vamos criar a area da imagem
        self.label_img = QLabel()
        self.label_img.setPixmap(QPixmap(".venv/imagem_destino.jpg"))
        self.label_img.setScaledContents(True)
        self.label_img.setFixedHeight(200)

        self.label_cidade = QLabel("Cidade:")
        self.label_cidade.setStyleSheet("QLabel{font-size:15pt; color:#454545}")

        self.edit_cidade = QLineEdit()
        self.edit_cidade.setStyleSheet("QLabel{font-size:15pt; padding:10px}")

        self.label_pais = QLabel("País:")
        self.label_pais.setStyleSheet("QLabel{font-size:15pt; color:#454545}")

        self.edit_pais = QLineEdit()
        self.edit_pais.setStyleSheet("QLabel{font-size:15pt; padding:10px}")

        self.label_descricao = QLabel("Descrição:")
        self.label_descricao.setStyleSheet("QLabel{font-size:15pt; color:#454545}")

        self.edit_descricao = QLineEdit()
        self.edit_descricao.setStyleSheet("QLabel{font-size:15pt; padding:10px}")

        self.botao_gravar = QPushButton ("Gravar:")
        self.botao_gravar.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.botao_gravar.clicked.connect(self.gravar)

        self.label_mensagem = QLabel()
        self.label_mensagem.setStyleSheet("QLabel{font-size:15pt}")
        self.label_mensagem.setFixedHeight(100)
                                          

        layout = QVBoxLayout()

        # Adicionaros componentes no layout
        layout.addWidget(self.label_img)
        layout.addWidget(self.label_cidade)
        layout.addWidget(self.edit_cidade)
        layout.addWidget(self.label_pais)
        layout.addWidget(self.edit_pais)
        layout.addWidget(self.label_descricao)
        layout.addWidget(self.edit_descricao)
        layout.addWidget(self.botao_gravar)
        layout.addWidget(self.label_mensagem)
        
        # Adicionar o layout a tela
        self.setLayout(layout)

    def gravar(self):
        # Configurar a conexão com o banco de dados
        con = mysql.connector.connect(
            host = "127.0.0.1",
            port = "3308",
            user = "root",
            password = "123@senac",
            database = "horizonte_viagens"
        )
        
        # Vamos criar um elemento que representa a navegação dentro do banco de dados. Ele será responsável por 
        # abrir o banco, abrir tabela, navegar entre os dados e gravar os dados, fechar a atabela e o banco.
        # Criaremos um cursor
        cursor = con.cursor()
        cursor.execute("insert into destinos(cidade, pais, descricao)values('"+self.edit_cidade.text()+"','"+self.edit_pais.text()+"','"+self.edit_descricao.text()+"')")
        # Comando para confirmar o comando de cadastro
        con.commit()

        # Fechar a conexão com o banco de dados
        con.close()

        # Limpar as caixas de texto
        self.edit_cidade.setText("")
        self.edit_pais.setText("")
        self.edit_descricao.setText("")

        self.label_mensagem.setText("Destino Cadastrado com Sucesso!")

#app = QApplication(sys.argv)
#janela = Cadastro_Destino()
#janela.show()
#app.exec()
       