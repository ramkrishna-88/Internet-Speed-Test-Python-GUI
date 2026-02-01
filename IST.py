#Internet Speed Test using Python with GUI.
from tkinter import *
import speedtest
#python code
def speedcheck():
    sp=speedtest.Speedtest()
    sp.get_servers()#here this fn is used for accessing the internet server.
    down=str(round(sp.download()/(10**6),3))+"Mbps"#this used for converting dytes in the mbps.
    uplod=str(round(sp.upload()/(10**6),3))+"Mbps"
    lab_down.config(text=down)#this fn is used for placing the downloading speed in  place of 00.
    lab_uplod.config(text=uplod)#this fn is used for placing the uploading speed in  place of 00.

#GUI.
sp=Tk()
sp.title("Internet Speed Taster")#give title of the window page
sp.geometry("500x700")#give geometry in height and width to window.
sp.config(bg="Blue")#give color of window.
lab=Label(sp,text="Internet Speed Taster", font=("Time New Roman",27,"bold"),bg="Blue",fg="red")#here bg change the background color of the text.
lab.place(x=55,y=40,height=50,width=390)

lab=Label(sp,text="Download Speed", font=("Time New Roman",27,"bold"))#here bg change the background color of the text.
lab.place(x=55,y=130,height=50,width=390)

lab_down=Label(sp,text="00", font=("Time New Roman",27,"bold"))#here bg change the background color of the text.
lab_down.place(x=55,y=200,height=50,width=390)

lab=Label(sp,text="Upload Speed", font=("Time New Roman",27,"bold"))#here bg change the background color of the text.
lab.place(x=55,y=290,height=50,width=390)

lab_uplod=Label(sp,text="00", font=("Time New Roman",27,"bold"))#here bg change the background color of the text.
lab_uplod.place(x=55,y=360,height=50,width=390)

button=Button(sp,text="Check Speed",font=("Time New Roman",20,"bold"),relief=RAISED,bg="red",command=speedcheck)#here in button use relief for showing buttons in 3d form.
button.place(x=150,y=460,height=50,width=200)


sp.mainloop()