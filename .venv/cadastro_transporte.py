import sys
import mysql.connector
from PyQt5. QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QComboBox, QMessageBox


class Cadastro_Transporte(QWidget):
    def __init__(self):
        super(). __init__()

        self.setWindowTitle("Cadastro de transporte")
        #self.seGeometry(50, 100, 800, 400)
        self.setFixedSize(800, 400)

        # Criação do layout horizontal
        h_layout = QHBoxLayout()

       
        # Coluna esquerda
        self.coluna_esquerda = QLabel()
        #self.coluna_esquerda.setFixedHeight(300)
        self.coluna_esquerda.setStyleSheet("QLabel{background-color: red;}")
        self.coluna_esquerda.setPixmap(QPixmap(".venv/transportes.png"))
        self.coluna_esquerda.setScaledContents(True)


        # Coluna direita
        
        self.coluna_direita = QLabel()
        self.coluna_direita.setFixedWidth(300)  # Ajuste conforme necessário
        self.coluna_direita.setStyleSheet("QLabel{background-color:;}")
        pixmap = QPixmap("")
        self.coluna_direita.setPixmap(pixmap.scaledToWidth(300))  # Mantém proporção

 
       
        v_layout = QVBoxLayout()

        #label para definir titulo cadastro de transporte
        self.titulo_label = QLabel("Cadastro de Transporte")
        self.titulo_label.setStyleSheet("QLabel{font-size:20pt; color:black}")
        v_layout.addWidget(self.titulo_label)


        #----------------Tipo de transporte---------------#
        self.tipo_label = QLabel ("Selecione um transporte:")
        self.tipo_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.tipo_combo = QComboBox()
        self.tipo_combo.setStyleSheet("QComboBox{font-size:12pt; padding:10px}")
        # Vamos adicionar as classificações com 2 parâmetros para a combrobox, sendo o primeiro parâmetro
        #o valor que aparece para o usuário e o segundo parâmetro é o valor que vai para o banco de dados
        self.tipo_combo.addItem("Aéreo",'Aéreo')
        self.tipo_combo.addItem("Rodoviário",'Rodoviário')
        self.tipo_combo.addItem("Aéreo + Rodoviário",'Aéreo + Rodoviário')
    

        v_layout.addWidget(self.tipo_label)
        v_layout.addWidget(self.tipo_combo)


        #----------------Companhia---------------#
        self.companhia_label = QLabel ("Companhia:")
        self.companhia_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.companhia_edit = QLineEdit()
        self.companhia_edit.setStyleSheet("QLineEdit{font-size:12pt; padding:8px}")

        v_layout.addWidget(self.companhia_label)
        v_layout.addWidget(self.companhia_edit)


        #----------------Companhia---------------#
        self.origem_label=QLabel("Selecione uma origem")
        self.origem_label.setStyleSheet("QLabel{font-size:10pt}")

        self.origem_combo=QComboBox()
        self.origem_combo.setStyleSheet("QCombo{font-size:12pt; padding:10px}")
        self.origem_combo.addItem("Selecione")

        # -------------------Destino-----------------

        self.destino_label=QLabel("Selecione um destino")
        self.destino_label.setStyleSheet("QLabel{font-size:10pt}")

        self.destino_combo=QComboBox()
        self.destino_combo.setStyleSheet("QCombo{font-size:12pt; padding:10px}")
        self.destino_combo.addItem("Selecione")

        v_layout.addWidget(self.origem_label)
        v_layout.addWidget(self.origem_combo)
        v_layout.addWidget(self.destino_label)
        v_layout.addWidget(self.destino_combo)


        #----------Adicionar um botão para cadastro----------#
        self.gravar_botao = QPushButton ("Gravar:")
        self.gravar_botao.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.gravar_botao.clicked.connect(self.gravar)
        v_layout.addWidget(self.gravar_botao)
        self.carregar_destino()

        #/////////////////////////////////////////////////////////////
        # adicionar o layout vertical com seus respectivos controles de formulario a culuna da direita
        self.coluna_direita.setLayout(v_layout)

        # Adicionar as colunas esquerda e direita ao layout
        h_layout.addWidget(self.coluna_esquerda)
        h_layout.addWidget(self.coluna_direita)

        # adicionar o layout na janela
        self.setLayout(h_layout)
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
        cursor.execute("insert into transportes(companhia,tipo,id_origem,id_destino)values('"+self.companhia_edit.text()+"','"+self.tipo_combo.currentData()+"',"+str(self.origem_combo.currentData())+","+str(self.destino_combo.currentData())+")")
        con.commit()
        con.close()

        caixa=QMessageBox(self)
        self.tipo_combo.setCurrentIndex(0)
        self.companhia_edit.clear()
        self.origem_combo.setCurrentIndex(0)
        self.destino_combo.setCurrentIndex(0)  
        caixa.setWindowTitle("Atenção")
        caixa.setText("Transporte cadastrada com sucesso!")
        caixa.setIcon(QMessageBox.Information)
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
            self.origem_combo.addItem(cidade,id)


        
    

#app = QApplication(sys.argv)
#janela = Cadastro_Transporte()
#janela.show()
#app.exec()