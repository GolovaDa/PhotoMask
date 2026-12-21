import cv2
import tkinter as tk
from tkinter import filedialog
import numpy as np



#Функции проекта
def select_image():
    filename =  filedialog.askopenfilename()
    print (filename[-4:])
    if filename=="":
        return
    else:
        if not(filename.lower()[-4:]==".jpg") and not(filename.lower()[-4:]==".png") and not(filename.lower()[-5:]==".jpeg"):
            return
        else:
            #Обработка фото для тк
            buffer = np.fromfile(filename, dtype=np.uint8)
            pho = cv2.imdecode(buffer, cv2.IMREAD_COLOR)

            if pho is None:  
                return
            
            height,width=pho.shape[:2]
            scale=min(900/width,700/height,1)
            if scale<1 :
                newheight=int(height*scale)   
                newwidht=int(width*scale)
                pho=cv2.resize(pho,(newheight,newwidht))
            
            succes,phot=cv2.imencode(".ppm",pho)
            photo=tk.PhotoImage(data=phot.tobytes())
            preview.config(image=photo)
            preview.image=photo


def pick_pix(event):
    pass


def pick_color(self,event=None):
    pass























#основное окно
window=tk.Tk()
window.title("PhotoMask")
preview=tk.Label(window)


#кнопки меню постановка их в меню
buttons=tk.Frame(window)
select=tk.Button(buttons,text="Выбрать фото",command=select_image)
pixpick=tk.Button(buttons,text="Выбрать пиксель",command=pixpick,state="disable")
selectcol=tk.Button(buttons,text="Выбрать цвет",command="",state="disabled")

select.pack(side="left",padx=10)
pixpick.pack(side="left",padx=10)
selectcol.pack(side="left",padx=10)
buttons.pack(pady=20)
preview.pack(pady=15)
#вывод меню
window.geometry("1100x1000")
window.mainloop()