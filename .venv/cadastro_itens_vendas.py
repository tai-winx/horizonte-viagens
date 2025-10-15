import sys
import mysql.connector
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import QObject, QThread, pyqtSignal
from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QLineEdit,QPushButton,QVBoxLayout,QHBoxLayout,QComboBox,QMessageBox

class Cadastro_Itens_Vendas(QWidget):
    
    def __init__(self):
        super().__init__()
        
        self.setGeometry(50,100,900,600)
        self.setFixedSize(900,600)
        # criação do layout horizontal
        h_layout = QHBoxLayout()

        # vamos criar duas labels que irão representar
        # as colunas esquerda e direita
        self.coluna_esquerda = QLabel()
        self.coluna_esquerda.setFixedWidth(400)
        # self.coluna_esquerda.setStyleSheet("QLabel{background-color:red}")
        self.coluna_esquerda.setPixmap(QPixmap(".venv/itens_vendas.png"))
        # Ajustar a imagem ao tamanho da label
        self.coluna_esquerda.setScaledContents(True)


        self.coluna_direita = QLabel()
        self.coluna_direita.setStyleSheet("QLabel{background-color:white}")
        # self.coluna_direita.setPixmap(QPixmap(".venv/hospedagem3.jpg"))

        # Vamos criar os componentes de formulário na 
        # coluna da direita. Iremos começar com a definição
        # do layout vertical
        v_layout = QVBoxLayout()
        
        self.titulo_label = QLabel("Cadastro de Itens do Venda")
        self.titulo_label.setStyleSheet("QLabel{font-size:15pt}")
        v_layout.addWidget(self.titulo_label)


        self.venda_label = QLabel("Selecione uma venda")
        self.venda_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.venda_combo = QComboBox()
        self.venda_combo.setStyleSheet("QCombo{font-size:12pt; padding:10px}")
        self.venda_combo.addItem('Selecione ... ',"null")
       


        v_layout.addWidget(self.venda_label)
        v_layout.addWidget(self.venda_combo)

        self.pacote_label = QLabel("Selecione o pacote")
        self.pacote_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.pacote_combo = QComboBox()
        self.pacote_combo.setStyleSheet("QCombo{font-size:12pt; padding:10px}")
        self.pacote_combo.addItem('Selecione ... ',"null")
       


        v_layout.addWidget(self.pacote_label)
        v_layout.addWidget(self.pacote_combo)
        

        self.hospedagem_label = QLabel("Selecione a Hospedagem")
        self.hospedagem_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.hospedagem_combo = QComboBox()
        self.hospedagem_combo.setStyleSheet("QCombo{font-size:12pt; padding:10px}")
        self.hospedagem_combo.addItem("Selecione ...","null")
        

        v_layout.addWidget(self.hospedagem_label)
        v_layout.addWidget(self.hospedagem_combo)
        


        self.transporte_label = QLabel("Selecione um Transporte")
        self.transporte_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.transporte_combo = QComboBox()
        self.transporte_combo.setStyleSheet("QCombo{font-size:12pt; padding:10px}")
        self.transporte_combo.addItem("Selecione ...","null")
        

        v_layout.addWidget(self.transporte_label)
        v_layout.addWidget(self.transporte_combo)




        self.quantidade_label = QLabel("Selecione uma Quantidade")
        self.quantidade_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        
        self.quantidade_combo = QComboBox()
        self.quantidade_combo.setStyleSheet("QCombo{font-size:12pt; padding:10px}")
        self.quantidade_combo.addItem("Selecione ...","null")
        self.quantidade_combo.addItem("1",1)
        self.quantidade_combo.addItem("2",2)
        self.quantidade_combo.addItem("3",3)
        self.quantidade_combo.addItem("4",4)
        self.quantidade_combo.addItem("5",5)
        

        v_layout.addWidget(self.quantidade_label)
        v_layout.addWidget(self.quantidade_combo)

        self.preco_unitario_label = QLabel("Preço Unitário")
        self.preco_unitario_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        self.preco_unitario_edit = QLineEdit()
        self.preco_unitario_edit.setStyleSheet("QCombo{font-size:12pt; padding:10px}")

        v_layout.addWidget(self.preco_unitario_label)
        v_layout.addWidget(self.preco_unitario_edit)



        self.data_inicio_label = QLabel("Data Início")
        self.data_inicio_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        self.data_inicio_edit = QLineEdit()
        self.data_inicio_edit.setStyleSheet("QLineEdit{font-size:12pt}")

        v_layout.addWidget(self.data_inicio_label)
        v_layout.addWidget(self.data_inicio_edit)


        self.data_fim_label = QLabel("Data Fim")
        self.data_fim_label.setStyleSheet("QLabel{font-size:15pt; color:#454545}")
        self.data_fim_edit = QLineEdit()
        self.data_fim_edit.setStyleSheet("QLineEdit{font-size:12pt}")

        v_layout.addWidget(self.data_fim_label)
        v_layout.addWidget(self.data_fim_edit)

        # --------------- Adicionar um botão para cadastro
        self.gravar_botao = QPushButton ("Gravar:")
        self.gravar_botao.setStyleSheet("QPushButton{font-size:15pt; color:black; background-color:#E6E6FA;}")
        self.gravar_botao.clicked.connect(self.gravar)

        v_layout.addWidget(self.gravar_botao)       
        self.carregar_transporte()
        self.carregar_pacote()
        self.carregar_hospedagem()
        self.carregar_venda()
        
        # adicionar o layout vertical com seus respectivos controles 
        # de formulário a coluna da direita.
        self.coluna_direita.setLayout(v_layout)
        # adicionar as colunas esquerda e direita ao layout
        h_layout.addWidget(self.coluna_esquerda)
        h_layout.addWidget(self.coluna_direita)

        # adicionar o layout na janela
        self.setLayout(h_layout)
    
    def gravar(self):
        con = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="123@senac",
            port="3308",
            database="horizonte_viagens"
        )
               
        cursor = con.cursor()
        cursor.execute("Insert into itens_venda(id_venda,id_hospedagem,id_transporte,id_pacote,quantidade,preco_unitario,data_inicio,data_fim)values("+str(self.venda_combo.currentData())+","+str(self.hospedagem_combo.currentData())+","+str(self.transporte_combo.currentData())+","+str(self.pacote_combo.currentData())+","+str(self.quantidade_combo.currentData())+","+self.preco_unitario_edit.text()+",'"+self.data_inicio_edit.text()+"','"+self.data_fim_edit.text()+"')")
        con.commit()
        con.close()

        caixa = QMessageBox(self)
        caixa.setWindowTitle("Atenção")
        caixa.setText("Venda cadastrada com sucesso!")
        caixa.setIcon(QMessageBox.Question)
        caixa.setStandardButtons(QMessageBox.Ok)
        caixa.show()
        caixa.exec_()


    def carregar_pacote(self):
        con = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="123@senac",
            port="3308",
            database="horizonte_viagens"
        )
        cursor = con.cursor()
        cursor.execute("Select id_pacote,nome_pacote from pacotes")
        resultado = cursor.fetchall()
        
        
        for d in resultado:
            id, nome = d
            self.pacote_combo.addItem(nome,id)
            
        con.close()


    def carregar_hospedagem(self):
        con = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="123@senac",
            port="3308",
            database="horizonte_viagens"
        )
        cursor = con.cursor()
        cursor.execute("Select id_hospedagem,nome_hotel from hospedagens")
        resultado = cursor.fetchall()
        
        
        for d in resultado:
            id, nome = d
            self.hospedagem_combo.addItem(nome,id)
            
        con.close()


    def carregar_transporte(self):
        con = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="123@senac",
            port="3308",
            database="horizonte_viagens"
        )
        cursor = con.cursor()
        cursor.execute("Select id_transporte,companhia from transportes")
        resultado = cursor.fetchall()
        
        
        for d in resultado:
            id, nome = d
            self.transporte_combo.addItem(nome,id)
            
        con.close()

    def carregar_venda(self):
        con = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="123@senac",
            port="3308",
            database="horizonte_viagens"
        )
        cursor = con.cursor()
        cursor.execute("Select id_venda,id_venda from vendas")
        resultado = cursor.fetchall()
        
        
        for d in resultado:
            id, nome = d
            self.venda_combo.addItem(str(nome),id)
            
        con.close()




#app = QApplication(sys.argv)
#janela = Cadastro_Itens_Vendas()
#janela.show()
#app.exec()
