import sys
import mysql.connector
from PyQt5. QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QComboBox, QMessageBox


class Cadastro_Hospedagem(QWidget):
    def __init__(self):
        super(). __init__()

        self.setGeometry(50, 100, 800, 400)
        self.setFixedSize(800, 400)

        # Criação do layout horizontal

        h_layout = QHBoxLayout()

        # Vamos criar duas labels que irao representar
        # colunas esquerda a direita
       
        # Coluna esquerda
        self.coluna_esquerda = QLabel()
        self.coluna_esquerda.setStyleSheet("QLabel{background-color: red;}")
        self.coluna_esquerda.setPixmap(QPixmap(".venv/hospedagem_1.jpg"))
        self.coluna_esquerda.setScaledContents(True)
        
        # ajusta a imagem ao tamanho da label
       

        # Coluna direita
        self.coluna_direita = QLabel()
        self.coluna_direita.setStyleSheet("QLabel{background-color:}")
        self.coluna_direita.setPixmap(QPixmap(".venv/hospedage.jpg"))
        self.coluna_direita.setScaledContents(True)
        # ajuda a imagem ao tamanho da label
       
       
        # Vamos criar os componentes de formulario na coluna da direita
        # Iremos começar com a definição do layout vertical
        v_layout = QVBoxLayout()
        #label para definir titulo cadastro de hospedagem
        self.titulo_label = QLabel("Cadastro de Hospedagem")
        self.titulo_label.setStyleSheet("QLabel{font-size:20pt; color:black}")
        v_layout.addWidget(self.titulo_label)

        self.nome_hotel_label = QLabel("Nome do Hotel:")
        self.nome_hotel_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")

        self.nome_hotel_edit = QLineEdit ()
        self.nome_hotel_edit.setStyleSheet("QLineEdit{font-size:12pt; padding:8px}")

        v_layout.addWidget(self.nome_hotel_label)
        v_layout.addWidget(self.nome_hotel_edit)

        #----------------Destinos---------------#
        self.destino_label = QLabel ("Selecione um destino:")
        self.destino_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.destino_combo = QComboBox()
        self.destino_combo.setStyleSheet("QComboBox{font-size:12pt; padding:10px}")
        self.destino_combo.addItem("Selecione ...")

        v_layout.addWidget(self.destino_label)
        v_layout.addWidget(self.destino_combo)

        #----------------Endereços da hospedagem---------------#
        self.endereco_label = QLabel ("Endereço:")
        self.endereco_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.endereco_edit = QLineEdit()
        self.endereco_edit.setStyleSheet("QLineEdit{font-size:12pt; padding:8px}")

        v_layout.addWidget(self.endereco_label)
        v_layout.addWidget(self.endereco_edit)

        #----------------Classificação---------------#
        self.classificacao_label = QLabel ("Selecione uma classificacão:")
        self.classificacao_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.classificacao_combo = QComboBox()
        self.classificacao_combo.setStyleSheet("QComboBox{font-size:12pt; padding:10px}")
        # Vamos adicionar as classificações com 2 parâmetros para a combrobox, sendo o primeiro parâmetro
        #o valor que aparece para o usuário e o segundo parâmetro é o valor que vai para o banco de dados
        self.classificacao_combo.addItem("1",1)
        self.classificacao_combo.addItem("2",2)
        self.classificacao_combo.addItem("3",3)
        self.classificacao_combo.addItem("4",4)
        self.classificacao_combo.addItem("5",5)

        v_layout.addWidget(self.classificacao_label)
        v_layout.addWidget(self.classificacao_combo)

        #----------Adicionar um botão para cadastro----------#
        self.gravar_botao = QPushButton ("Gravar:")
        self.gravar_botao.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.gravar_botao.clicked.connect(self.gravar)

        v_layout.addWidget(self.gravar_botao)
        self.carregar_destino()

       
        # adicionar o layout vertical com seus respectivos controles de formulario a culuna da direita
        self.coluna_direita.setLayout(v_layout)

        # Adicionar as colunas esquerda e direita ao layout
        h_layout.addWidget(self.coluna_esquerda)
        h_layout.addWidget(self.coluna_direita)
    

        # adicionar o layout na janela
        self.setLayout(h_layout)

    def gravar(self):
        con = mysql.connector.connect(
            host = "127.0.0.1",
            port = "3308",
            user = "root",
            password = "123@senac",
            database = "horizonte_viagens"
        )
        cursor = con.cursor()
        cursor.execute("insert into hospedagens(nome_hotel,id_destino,endereco,classificacao)values('"+self.nome_hotel_edit.text()+"',"+str(self.destino_combo.currentIndex())+",'"+self.endereco_edit.text()+"',"+str(self.classificacao_combo.currentData())+")")
        con.commit()
        con.close

        caixa = QMessageBox(self)
        caixa.setWindowTitle("Atenção")
        caixa.setText("Hospedagem cadastrada com sucesso!")
        caixa.setIcon(QMessageBox.Question)
        caixa.setStandardButtons(QMessageBox.Ok)
        caixa.show()

    def carregar_destino(self):
        con = mysql.connector.connect(
            host = "127.0.0.1",
            user = "root",
            password = "123@senac",
            port = "3308",
            database = "horizonte_viagens"
        )

        cursor = con.cursor()
        cursor.execute("Select id_destino, cidade from destinos")
        resultado = cursor.fetchall()
        for d in resultado:
            id, cidade = d
            self.destino_combo.addItem(cidade,id)




#app = QApplication(sys.argv)
#janela = Cadastro_Hospedagem()
#janela.show()
#app.exec()