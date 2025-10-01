
#importando modulos necessarios
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivymd.app import MDApp
from kivymd.uix.textfield import MDTextField
from kivy.metrics import dp

#definindo a string KV que contem a descriçao de interface 
KV = '''
<CalculatorApp>:
    orientation: 'vertical'
    padding: dp(10) #para os botoes não ficarem encostados nas bordas da tela
    spacing: dp(10) #espaço entre os botoes ####dp significa: density-independent pixels

    MDTextField:
        id: input_field
        hint_text: "insira seu numero" 
        helper_text_mode: "on_focus"
        input_filter: "float"
        size_hint_y: None  #controla quanto espaço o botao ocupa em relação ao layout #### sem este comando o botao fica achatado
        height: dp(60) #como coloquei "none" no "size_hit_y" aqui defino o quanto de espaço

    GridLayout:
        cols: 4 #vai organizar os botoes em 4 colunas.
        spacing: dp(12)
        size_hint_y: None
        height: self.minimum_height #self.minimum_height é uma propriedade automática do Kivy. ###
                        #Ela faz o layout calcular a menor altura possível que ainda acomoda todos os widgets filhos (botoes)

        # --- Números ---
        MDButton:
            style: "filled"
            md_bg_color: 0.2, 0.6, 1, 1   # azul
            on_press: app.on_number_press(1)
            MDButtonText:
                text: "1"

        MDButton:
            style: "filled"
            md_bg_color: 0.2, 0.6, 1, 1
            on_press: app.on_number_press(2)
            MDButtonText:
                text: "2"

        MDButton:
            style: "filled"
            md_bg_color: 0.2, 0.6, 1, 1
            on_press: app.on_number_press(3)
            MDButtonText:
                text: "3"

        # --- Operadores ---
        MDButton:
            style: "filled"
            md_bg_color: 1, 0.6, 0, 1   # laranja
            on_press: app.on_operator_press("+")
            MDButtonText:
                text: "+"

        MDButton:
            style: "filled"
            md_bg_color: 0.2, 0.6, 1, 1
            on_press: app.on_number_press(4)
            MDButtonText:
                text: "4"

        MDButton:
            style: "filled"
            md_bg_color: 0.2, 0.6, 1, 1
            on_press: app.on_number_press(5)
            MDButtonText:
                text: "5"

        MDButton:
            style: "filled"
            md_bg_color: 0.2, 0.6, 1, 1
            on_press: app.on_number_press(6)
            MDButtonText:
                text: "6"

        MDButton:
            style: "filled"
            md_bg_color: 1, 0.6, 0, 1
            on_press: app.on_operator_press("-")
            MDButtonText:
                text: "-"

        MDButton:
            style: "filled"
            md_bg_color: 0.2, 0.6, 1, 1
            on_press: app.on_number_press(7)
            MDButtonText:
                text: "7"

        MDButton:
            style: "filled"
            md_bg_color: 0.2, 0.6, 1, 1
            on_press: app.on_number_press(8)
            MDButtonText:
                text: "8"

        MDButton:
            style: "filled"
            md_bg_color: 0.2, 0.6, 1, 1
            on_press: app.on_number_press(9)
            MDButtonText:
                text: "9"

        MDButton:
            style: "filled"
            md_bg_color: 1, 0.6, 0, 1
            on_press: app.on_operator_press("*")
            MDButtonText:
                text: "*"

        # --- Ações especiais ---
        MDButton:
            style: "filled"
            md_bg_color: 0.55, 0, 0, 1   # vermelho
            on_press: app.clear_input()
            MDButtonText:
                text: "C"

        MDButton:
            style: "filled"
            md_bg_color: 0.2, 0.6, 1, 1
            on_press: app.on_number_press(0)
            MDButtonText:
                text: "0"

        MDButton:
            style: "filled"
            md_bg_color: 0, 0.7, 0, 1   # verde
            on_press: app.calculate_result()
            MDButtonText:
                text: "="

        MDButton:
            style: "filled"
            md_bg_color: 1, 0.6, 0, 1
            on_press: app.on_operator_press("/")
            MDButtonText:
                text: "/"
'''

# definindo a classe Calculatorapp que herda de BoxLayout
class CalculatorApp(BoxLayout):
    # método chamado quando um numero é pressionado 
    def on_number_press(self, number):
        current_text = self.ids.input_field.text
        new_text = f"{current_text}{number}"
        self.ids.input_field.text = new_text

# metodo chamado quando o operador é pressionado 
    def on_operator_press(self, operator):
        current_text = self.ids.input_field.text
        new_text = f"{current_text} {operator} "
        self.ids.input_field.text = new_text

# metodo chamado para limpar a entrada
    def clear_input(self):
        self.ids.input_field.text = ""

# metodo chamado para calcular o resultado da expressão
    def calculate_result(self):
        try:
            result = eval(self.ids.input_field.text)
            self.ids.input_field.text = str(result)
        except Exception as e:  
            self.ids.input_field.text = "Erro"

# Definindo classe CalculatorMDApp que erda do MDApp 
class CalculatorMDApp(MDApp):
    # Metodo chamado para construir o aplicativo 
    def build(self):
        return CalculatorApp()

    #metodo chamado para interagir com as instancias do CalculatorApp
    def on_number_press(self, number):
        self.root.on_number_press(number)
        
    def on_operator_press(self, operator):
        self.root.on_operator_press(operator)

    def clear_input(self):
        self.root.clear_input()

    def calculate_result(self):
        self.root.calculate_result()

# Verificando se o script esta executando corretamente 
if __name__ == "__main__":
    #Carregando o string KV usando Builder
    Builder.load_string(KV)
    #Iniciando o aplicativo MD
    CalculatorMDApp().run()