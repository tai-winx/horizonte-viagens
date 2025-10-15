import sys
import mysql.connector
from PyQt5. QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QComboBox, QMessageBox


class Cadastro_Itens_Pacote(QWidget):
    def __init__(self):
        super(). __init__()

        self.setWindowTitle("Itens do Pacote")
        self.setGeometry(700,350,500,400)
        self.setStyleSheet
        

        v_layout = QVBoxLayout()
        #label para definir titulo cadastro de transporte
        self.titulo_label = QLabel("Cadastro de Itens Pacote")
        self.titulo_label.setStyleSheet("QLabel{font-size:20pt; color:black}")
        v_layout.addWidget(self.titulo_label)
        self.setStyleSheet("background-color:")


        # -------------------ID Pacote-----------------
        self.pacote_label=QLabel("Selecione um Pacote")
        self.pacote_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")

        self.pacote_combo=QComboBox()
        self.pacote_combo.setStyleSheet("QCombo{font-size:12pt; padding:10px}")
        self.pacote_combo.addItem("Selecione")



        # -------------------ID Hospedagem-----------------
        self.hospedagem_label=QLabel("Selecione uma hospedagem")
        self.hospedagem_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")

        self.hospedagem_combo=QComboBox()
        self.hospedagem_combo.setStyleSheet("QCombo{font-size:12pt; padding:10px}")
        self.hospedagem_combo.addItem("Selecione")


        # -------------------ID Transporte-----------------
        self.transporte_label=QLabel("Selecione um transporte")
        self.transporte_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")

        self.transporte_combo=QComboBox()
        self.transporte_combo.setStyleSheet("QCombo{font-size:12pt; padding:10px}")
        self.transporte_combo.addItem("Selecione")

        #-----------------------------------------------------
        v_layout.addWidget(self.pacote_label)
        v_layout.addWidget(self.pacote_combo)
        v_layout.addWidget(self.hospedagem_label)
        v_layout.addWidget(self.hospedagem_combo)
        v_layout.addWidget(self.transporte_label)
        v_layout.addWidget(self.transporte_combo)


        
        #/////////////////////////////////////////////////////////////
        # adicionar o layout a tela
        self.setLayout(v_layout)
        #/////////////////////////////////////////////////////////////

        #----------Adicionar um botão para cadastro----------#
        self.gravar_botao = QPushButton ("Gravar:")
        self.gravar_botao.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.gravar_botao.clicked.connect(self.gravar)
        v_layout.addWidget(self.gravar_botao)
        self.carregar_pacotes()
        self.carregar_hospedagem()
        self.carregar_transporte()


        #/////////////////////////////////////////////////////////////

    def gravar(self):
        con = mysql.connector.connect(
            host = "127.0.0.1",
            port = "3308",
            user = "root",
            password = "123@senac",
            database = "horizonte_viagens"
        )

        cursor=con.cursor()
        cursor.execute("insert into itens_pacote(id_pacote, id_hospedagem, id_transporte)values("+str(self.pacote_combo.currentIndex())+","+str(self.hospedagem_combo.currentIndex())+","+str(self.transporte_combo.currentIndex())+")")
        con.commit()
        con.close()

        caixa = QMessageBox(self)
        self.pacote_combo.setCurrentIndex(0)
        self.hospedagem_combo.setCurrentIndex(0)
        self.transporte_combo.setCurrentIndex(0)
        caixa.setWindowTitle("Atenção")
        caixa.setText("Transporte cadastrada com sucesso!")
        caixa.setIcon(QMessageBox.Question)
        caixa.setStandardButtons(QMessageBox.Ok)
        caixa.show()

    def carregar_pacotes(self):
        con = mysql.connector.connect(
            host = "127.0.0.1",
            user = "root",
            password = "123@senac",
            port = "3308",
            database = "horizonte_viagens"
        )

        cursor = con.cursor()
        cursor.execute("Select id_pacote, descricao from pacotes")
        resultado = cursor.fetchall()
        for d in resultado:
            id, descricao = d
            self.pacote_combo.addItem(descricao,id)

        #----------------------------------------------

    def carregar_hospedagem(self):
        con = mysql.connector.connect(
            host = "127.0.0.1",
            user = "root",
            password = "123@senac",
            port = "3308",
            database = "horizonte_viagens"
        )

        cursor = con.cursor()
        cursor.execute("Select id_hospedagem, nome_hotel from hospedagens")
        resultado = cursor.fetchall()
        for d in resultado:
            id, nome_hotel = d
            self.hospedagem_combo.addItem(nome_hotel,id)

        #----------------------------------------------

    def carregar_transporte(self):
        con = mysql.connector.connect(
            host = "127.0.0.1",
            user = "root",
            password = "123@senac",
            port = "3308",
            database = "horizonte_viagens"
        )

        cursor = con.cursor()
        cursor.execute("Select id_transporte, tipo from transportes")
        resultado = cursor.fetchall()
        for d in resultado:
            id, tipo = d
            self.transporte_combo.addItem(tipo,id)



        
    

#app = QApplication(sys.argv)
#janela = Cadastro_Itens_Pacote()
#janela.show()
#app.exec()