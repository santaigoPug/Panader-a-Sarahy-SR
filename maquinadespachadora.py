from tkinter import*
from PIL import Image,ImageTk
ventanaCM=Tk()
ventanaCM.title("maquina de lechitas santa clara CM")
ventanaCM.geometry("850x600")
ventanaCM.config(bg="#fff3cd")
lblTituloCM=Label(ventanaCM,text="Maquina de lechitas santa clara",font=("Comic Sans MS",20,"bold"), bg="#fff3cd",fg="#8b451333")
lblTituloCM.pack(pady=10)
lblTextolechitas = Label(ventanaCM, text="Elige tu lechita:", font=("Comic Sans MS", 14), bg="#fff3cd")
lblTextolechitas.pack()
imgchocolateCM=ImageTk.photoImage(Image.open("download.jpg").resize((100,100)))
imgfreesaCM=ImageTk.photoImage(Image.open("fresa.jpg").resize((100,100)))
imgvainillaCM=ImageTk.photoImage(Image.open("vainilla.jpg").resize((100,100)))
lechitasseleccionadoCM=StringVar() 
framelechitasCM=Frame(ventanaCM, bg="#fff3cd")
framelechitasCM.pack(pady=10)
Radiobutton(framelechitasCM, text="chocolate $15",variable=lechitasseleccionadoCM,value="chocolate",image=imgchocolateCM,compound="top",bg="#fff3cd").pack(side="left",padx=10)
Radiobutton(framelechitasCM,text="fresa$15",variable=lechitasseleccionadoCM,value="fresa",image=imgfreesaCM,compound="top",bg="#fff3cd").pack(side="left",padx=10)
Radiobutton(framelechitasCM,text="vainilla$15",variable=lechitasseleccionadoCM,value="vainilla",image=imgvainillaCM,compound="top",bg="#fff3cd").pack(side="left",padx=10)
lbltextomonedas=Label(ventanaCM ,text="inserta tus monedas:",font=("comic Sans MS",14),bg="#fffcd")
lbltextomonedas.pack(pady=10)
img10=ImageTk.photoimage(Image.open("modena10.jpg").resize((70,70)))
img5=ImageTk.photoimage(Image.open("modena5.jpg").resize((70,70)))
img2=ImageTk.photoimage(Image.open("moneda2.jpg").resize((70,70)))
dinerototal=DoubleVar() 
dinerototal.set(0) 
lblTotal = Label(ventanaCM, text="Dinero ingresado: $0.00",
                 font=("Comic Sans MS", 14, "bold"), bg="#fff3cd")
lblTotal.pack(pady=10)

frameMonedas=Frame(ventanaCM,bg="#fff3cd")
frameMonedas.pack()
Button (frameMonedas),image=modena10, bg="#fff3cd",
       command=lambda:(dinerototal.get(dinerototal.get(+10)
lbltotal.connfig(text=f"dineroingresado:${dinerototal.get():2f}"))).pack(side="left",padx=5)

button(framemonedas,image=modena5,bg="#fff3cd",
command=lambda:(dinerototal.set(dinerototal.get()+5))
lbtotal.config(text=f"dinero ingresado:${dinerototal.get():.2f}"))).pack(side="left",padx=5)
button(framemonedas,image=moneda2,bg="#fff3cd",)
command=lambda:(dineroto
lblresultado=label(ventana,text="f"font=("comic sans ms",14),bg="#fff3cd")
lblresultado.pack(pady=10)
button(ventana,text="comprar",bg="#ffb347",font=("comic sans ms",16,"bold"),
command=lambda:lblresultado.config(text="elige tu lechita."if lechita seleccionada.get()==""else("dinero" isuficiente."ifdinero total.get()")
(5 if lechita seleccionada.get()=="chocolate"else
else f"compraste{leche seleccionada.get()}.)"/ntu cambio es ${dinerototal.get()-(15 if lechitasseleccionado.get()==10 if lechitasseleccionado.get==vainilla else 20):.2f}))pack(pady=10)
label(ventana,text="proyecto maquina de lechitas,font("comic sans ms,10,"italic"),
bg="#fff3cd,fg="#8b4513")pack(side="bottom",pady=10)
ventana.mailopp()



























.
r





 













                                   