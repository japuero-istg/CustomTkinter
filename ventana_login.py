import customtkinter as ctk #  tkinter Mejorado tiene todas la funciones de TK.

class Etiquetas (ctk.CTkLabel) :#Clase para los label(etiquetas)
    def __init__(self, master, texto, color,**kwargs) :# **kwargs=Captura todos los argumentos adicionales
        super().__init__(master, text=texto, text_color=color,**kwargs)


class Entradas(ctk.CTkEntry):#Clase para los inputs(ingreso x teclado)
    def __init__(self,master,**kwargs):
        super ().__init__(master,**kwargs)


class Teclas(ctk.CTkButton): #Clase para Botones ( ejecuta eventos)
    def __init__(self,master, **kwargs) :
        super().__init__(master,**kwargs)


#Clase Principal Donde cada objeto de las clases que estan arriba son llamadas
class VentanaP(ctk.CTk) :
    def __init__(self) :
        super().__init__()
        self.geometry("760x460") #Dimensiones de la ventana
        self.title("Login Panel") #Titulo de la Ventana
        self.resizable(False,False) #Redimensiona  la Ventana
        self.iconbitmap("assets/favicon.ico") #Coloca un ico en la Ventana

#llamada a los objetos de la clase CtkLabel
        titulo_form = Etiquetas(
        self,
        texto="Login Form",
        color="gold",
        font=("Roboto", 35)
        )
        titulo_form.place(x=300, y=80)
        titulo_user =Etiquetas(
        self,
        texto="Username: ",
        color="snow",
        font=("Roboto",20)
        )
        titulo_user.place(x=200,y=160)
        titulo_clave = Etiquetas(
        self,
        texto="Password: ",
        color="snow",
        font=("Roboto",20)
        )
        titulo_clave.place(x=200,y=210)

#llamadas a los objetos de la clase CtkEntry
        ingreso_user = Entradas(
        self,
        width=250,
        height=35,
        border_color="white",
        border_width=2,
        placeholder_text="Ingrese su usuario:"
        )
        ingreso_user.place(x=320,y=160)
        ingreso_clave = Entradas(
        self,
        width=250,
        height=35,
        border_width=2,
        border_color="white",
        placeholder_text="Ingrese su clave:"
        )
        ingreso_clave.place(x=320,y=210)

#llamadas a los objetos de la clase CtkButton
        login_btn = Teclas(
        self,
        text="Iniciar sesión:",
        width=180,
        height=50,
        fg_color="#007ACC",
        hover_color="#005A99",
        text_color="white",
        font=("Roboto", 18, "bold"),
        corner_radius=10)
        login_btn.place(x=200,y=300)

        unirse_btn =Teclas(
        self,
        text="Registrate: ",
        width=180,
        height=50,
        fg_color="#007ACC",
        hover_color="#005A99",
        text_color="white",
        font=("Roboto", 18, "bold"),
        corner_radius=10)
        unirse_btn.place(x=500, y=300)

ventana = VentanaP() #llamadas Clase Principal
ventana.mainloop() #llamada a un blucle infinito para que no se cierre la ventana
