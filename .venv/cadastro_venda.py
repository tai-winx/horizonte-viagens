import sys
import mysql.connector
from PyQt5. QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QComboBox, QMessageBox


class Cadastro_Venda(QWidget):
    def __init__(self):
        super(). __init__()

        self.setWindowTitle("Cadastro de venda")
        #self.seGeometry(50, 100, 800, 400)
        self.setFixedSize(800, 400)

        # Criação do layout horizontal
        h_layout = QHBoxLayout()

       
        # Coluna esquerda
        self.coluna_esquerda = QLabel()
        #self.coluna_esquerda.setFixedHeight(300)
        self.coluna_esquerda.setStyleSheet("QLabel{background-color: red;}")
        self.coluna_esquerda.setPixmap(QPixmap(".venv/venda.png"))
        self.coluna_esquerda.setScaledContents(True)


        # Coluna direita
        
        self.coluna_direita = QLabel()
        self.coluna_direita.setFixedWidth(300)  # Ajuste conforme necessário
        self.coluna_direita.setStyleSheet("QLabel{background-color:;}")
        pixmap = QPixmap("")
        self.coluna_direita.setPixmap(pixmap.scaledToWidth(300))  # Mantém proporção

 
       
        v_layout = QVBoxLayout()

        #label para definir titulo cadastro de transporte
        self.titulo_label = QLabel("Cadastro de Venda")
        self.titulo_label.setStyleSheet("QLabel{font-size:20pt; color:black}")
        v_layout.addWidget(self.titulo_label)


        #----------------Nome---------------#
        self.nome_label = QLabel ("Selecione um cliente:")
        self.nome_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.nome_combo = QComboBox()
        self.nome_combo.setStyleSheet("QComboBox{font-size:12pt; padding:10px}")
        # Vamos adicionar as classificações com 2 parâmetros para a combrobox, sendo o primeiro parâmetro
        #o valor que aparece para o usuário e o segundo parâmetro é o valor que vai para o banco de dados
        self.nome_combo.addItem("Selecione")

    

        v_layout.addWidget(self.nome_label)
        v_layout.addWidget(self.nome_combo)


        #----------------Valor Total---------------#
        self.valor_total_label = QLabel ("valor Total:")
        self.valor_total_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.valor_total_edit = QLineEdit()
        self.valor_total_edit.setStyleSheet("QLineEdit{font-size:12pt; padding:8px}")

        v_layout.addWidget(self.valor_total_label)
        v_layout.addWidget(self.valor_total_edit)


        #----------------Status Pagamento---------------#
        self.status_pagamento_label=QLabel("Status Pagamento:")
        self.status_pagamento_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")

        self.status_pagamento_combo=QComboBox()
        self.status_pagamento_combo.setStyleSheet("QComboBox{font-size:12pt; padding:10px}")
        self.status_pagamento_combo.addItem("Selecione")
        self.status_pagamento_combo.addItem("Pendente")
        self.status_pagamento_combo.addItem("Recusado")
        self.status_pagamento_combo.addItem("Cancelado")
        self.status_pagamento_combo.addItem("Pago")


        v_layout.addWidget(self.status_pagamento_label)
        v_layout.addWidget(self.status_pagamento_combo)


        #----------Adicionar um botão para cadastro----------#
        self.gravar_botao = QPushButton ("Gravar:")
        self.gravar_botao.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.gravar_botao.clicked.connect(self.gravar)
        v_layout.addWidget(self.gravar_botao)
        self.carregar_clientes()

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
        cursor.execute("insert into vendas(id_cliente,valor_total,status_pagamento)values("+str(self.nome_combo.currentIndex())+","+self.valor_total_edit.text()+",'"+self.status_pagamento_combo.currentText()+"')")
        con.commit()
        con.close()

        caixa = QMessageBox(self)
        self.nome_combo.setCurrentIndex(0)
        self.valor_total_edit.clear()
        self.status_pagamento_combo.setCurrentIndex(0)
        caixa.setWindowTitle("Atenção")
        caixa.setText("Venda cadastrada com sucesso!")
        caixa.setIcon(QMessageBox.Question)
        caixa.setStandardButtons(QMessageBox.Ok)
        caixa.show()

    def carregar_clientes(self):
        con = mysql.connector.connect(
            host = "127.0.0.1",
            user = "root",
            password = "123@senac",
            port = "3308",
            database = "horizonte_viagens"
        )

        cursor = con.cursor()
        cursor.execute("Select id_cliente, nome from clientes")
        resultado = cursor.fetchall()
        for d in resultado:
            id, nome = d
            self.nome_combo.addItem(nome,id)


        
    

#app = QApplication(sys.argv)
#janela = Cadastro_Venda()
#janela.show()
#app.exec()