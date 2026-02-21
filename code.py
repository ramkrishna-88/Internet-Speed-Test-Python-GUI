from tkinter import *
import speedtest
def speedcheck():
    sp=speedtest.Speedtest()
    sp.get_servers()
    down=str(round(sp.download()/(10**6),3))+"Mbps"
    uplod=str(round(sp.upload()/(10**6),3))+"Mbps"
    lab_down.config(text=down)
    lab_uplod.config(text=uplod)

sp=Tk()
sp.title("Internet Speed Taster")
sp.geometry("500x700")
sp.config(bg="Blue")
lab=Label(sp,text="Internet Speed Taster", font=("Time New Roman",27,"bold"),bg="Blue",fg="red")
lab.place(x=55,y=40,height=50,width=390)

lab=Label(sp,text="Download Speed", font=("Time New Roman",27,"bold"))
lab.place(x=55,y=130,height=50,width=390)

lab_down=Label(sp,text="00", font=("Time New Roman",27,"bold"))
lab_down.place(x=55,y=200,height=50,width=390)

lab=Label(sp,text="Upload Speed", font=("Time New Roman",27,"bold"))
lab.place(x=55,y=290,height=50,width=390)

lab_uplod=Label(sp,text="00", font=("Time New Roman",27,"bold"))
lab_uplod.place(x=55,y=360,height=50,width=390)

button=Button(sp,text="Check Speed",font=("Time New Roman",20,"bold"),relief=RAISED,bg="red",command=speedcheck)
button.place(x=150,y=460,height=50,width=200)


sp.mainloop()