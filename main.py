import cv2
import tkinter as tk
from tkinter import filedialog,  colorchooser
import numpy as np

hsv=""
diff=None
new_h=None
result=None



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
                pho = cv2.resize(pho, (newwidht, newheight))
            
            succes,phot=cv2.imencode(".ppm",pho)
            photo=tk.PhotoImage(data=phot.tobytes())
            preview.config(image=photo)
            preview.image=photo
            global hsv
            hsv = cv2.cvtColor(pho, cv2.COLOR_BGR2HSV)
            pixpick.config(state='normal')
def update_photo(value=None):
    global result,colmask

    if diff is None:
        return

    #Создание маски
    colmask=cv2.inRange(diff,0,slider.get())
    colmask[(hsv[:,:,1]<50)|(hsv[:,:,2]<50)]=0

    #Обработка фотографии
    result=hsv.copy()

    if new_h is None:
        result[colmask==0,2]//=3
    else:
        result[colmask==255,0]=new_h

    result=cv2.cvtColor(result,cv2.COLOR_HSV2BGR)

    #Обновление фотографии
    succes,phot=cv2.imencode(".ppm",result)
    photo=tk.PhotoImage(data=phot.tobytes())
    preview.config(image=photo)
    preview.image=photo


def get_pixel(event):
    global diff
    x,y=event.x,event.y

    if not (0<=x<hsv.shape[1] and 0<=y<hsv.shape[0]):
        return

    h,s,v=hsv[y,x]

    diff=cv2.absdiff(hsv[:,:,0],int(h))
    diff=np.minimum(diff,180-diff)

    update_photo()

    preview.unbind("<Button-1>")
    preview.config(cursor="")
    selectcol.config(state="normal")





def pick_pix():
    preview.config(cursor="crosshair")
    preview.bind("<Button-1>",get_pixel)


def pick_color():
    global new_h
    rgb,hex_color=colorchooser.askcolor()

    if rgb is None:
        return

    pixel=np.array([[rgb]],dtype=np.uint8)
    newcolor=cv2.cvtColor(pixel,cv2.COLOR_RGB2HSV)
    new_h=newcolor[0,0,0]

    update_photo()






#основное окно
window=tk.Tk()
window.title("PhotoMask")
preview=tk.Label(window)


#кнопки меню постановка их в меню
buttons=tk.Frame(window)
select=tk.Button(buttons,text="Выбрать фото",command=select_image)
pixpick=tk.Button(buttons,text="Выбрать пиксель",command=pick_pix,state="disable")
selectcol=tk.Button(buttons,text="Выбрать цвет",command=pick_color,state="disabled")

select.pack(side="left",padx=10)
pixpick.pack(side="left",padx=10)
selectcol.pack(side="left",padx=10)
buttons.pack(pady=20)
preview.pack(pady=15)

slider=tk.Scale(window,from_=0,to=90,orient="horizontal",
                length=300,label="Допуск оттенка",resolution=1,command=update_photo)
slider.set(10)
slider.pack()

#вывод меню
window.geometry("1100x1000")
window.mainloop()