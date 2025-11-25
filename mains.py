# its not a actual mainn file so don't run this file at all 
from tkinter import *
from PIL import ImageTk,Image,ImageGrab
import time 
from tkinter.filedialog import askopenfile
from tkinter import filedialog
import os 
from shutil import copy2 
import subprocess
from tkinter import messagebox
import tkinter as tk

from tkvideo import tkvideo     
import geocoder   
from datetime import datetime                  

global video_label 
global video_label1
# welcomewin window code 

welcomewin = Tk()
height = 250
width = 700
screen_width = welcomewin.winfo_screenwidth()
screen_height = welcomewin.winfo_screenheight()
x = (screen_width/2) - (width/2)
y = (screen_height/2) - (height/2) 


def home_window():
    home_win = Tk()
    home_win.state('zoomed')
    home_win.title("DELTA SEA MINE DETECTOR")
    home_win.config(bg='#272727')


    label1 =Label(home_win,text="Delta Sea Mine Detector",fg='white',bg='#272727')
    label1.configure(font =("Exo 2", 25, "bold")) 
    label1.place(x=500,y=30)

    frame = Frame(home_win, width=1230, height=200,bg="#272727")
    frame.pack()
    frame.place(x = 100, y = 100)

    # Create an object of tkinter ImageTk
    img = ImageTk.PhotoImage(Image.open("mine.png"))

    # Create a Label Widget to display the text or Image
    label = Label(frame, image = img,width=1230,height=200)
    label.place(x=0,y=0)

    btnframe = Frame(home_win,width=1200,height=460,bg="#272727",highlightbackground="white", highlightthickness=2)
    btnframe.place(x = 150, y = 330) 
    
    btn1 = Button(btnframe, text = "Select Image")
    btn1.configure(font=('Exo 2 ',8 ,"bold"),bg="#272727",fg="white", command = lambda: upload_image())
    btn1.place(x=450,y=20)

    btn2 = Button(btnframe, text = "Select Video")
    btn2.configure(font=('Exo 2 ',8 ,"bold"),bg="#272727",fg="white", command = lambda: video_file())
    btn2.place(x=550,y=20)

    btn3 = Button(btnframe, text = "Live Detector")
    btn3.configure(font=('Exo 2 ',8 ,"bold"),bg="#272727",fg="white", command = lambda: start_live())
    btn3.place(x=650,y=20)

    urimg = Label(btnframe,text = 'Your Uploaded File: ', bg='#272727', fg='white' )
    urimg.configure(font =('Exo 2 ', 10 ,'bold'))
    urimg.place(x=50, y = 10)
    
    urresult = Label(btnframe,text = 'Your Result File: ', bg='#272727', fg='white' )
    urresult.configure(font =('Exo 2 ', 10 ,'bold'))
    urresult.place(x=810, y = 10)

    MN = Label(btnframe,text = "Note - \"For recent results  please visit C:/Users/anike/Desktop/DELTA SEA MINE DETECTOR/Results\"  ", bg='#272727', fg='yellow' )
    MN.configure(font =('Exo 2 ', 10 ,'bold'))
    MN.place(x=100, y = 400)

    def upload_image():
        file_path = filedialog.askopenfilename(filetypes = [('Jpg Files', '*.jpg')])
        
        if file_path:
            # Print the absolute path of the selected file
            print(f"The file is located at: {os.path.abspath(file_path)}")

            # Ask the user if they want to copy the file to a directory
            # copy_choice = tk.messagebox.askyesno("Copy File", "Do you want to copy this file to a directory?")

            # if copy_choice:
                # Ask the user to select a directory to copy the file to
            destination_directory = 'C:\\Users\\anike\\Desktop\\DELTA SEA MINE DETECTION Updated\\User_Data'

            if destination_directory:
                    # Copy the file to the selected directory
                    file_name = os.path.basename(file_path)
                    destination_path = os.path.join(destination_directory, file_name)
                    copy2(file_path, destination_path)
                    print(f"File copied to: {destination_path}")
                    d = destination_directory  + '/' + file_name

                    print(d)

                    f = open('path.txt','w')
                    f.write(d)
                    f.close()
                    
                   # Build the command
                    f= open('path.txt','r')
                    path = f.read()
                    f.close()
                    

                    

                    original_image = Image.open(path)

                    # Resize the image
                    resized_image = original_image.resize((400, 300), Image.LANCZOS)

                    # Create a PhotoImage object from the resized image
                    img1 = ImageTk.PhotoImage(resized_image)

                    # Create a label and set the image attribute
                    label1img = Label(btnframe, image=img1, bg='white')

                    label1img.image = img1  # Keep a reference to prevent garbage collection
                    label1img.place(x=30,y=30)
                    


                    command = [
                        'python', 'C:\\Users\\anike\\Desktop\\DELTA SEA MINE DETECTION Updated\\yolov5\\detect.py',
                        '--source', path,
                        '--weights', 'C:\\Users\\anike\Desktop\\DELTA SEA MINE DETECTION Updated\\best.pt'
                     ]
                    
                    btn4 = Button(btnframe, text='Detect', width=20, command = lambda: detect())
                    btn4.configure(font=('Exo 2 ',8 ,"bold"),bg="#272727",fg="white")
                    btn4.place(x = 550, y = 150)

                #    original_image1 = Image.open('C:/Users/HP/Desktop/DELTA SEA MINE DETECTOR/yolov5/runs/detect/exp44/2.jpg')

                    # Resize the image
                    
                    
                   
                    


                    # def btndtect():
                    #     loading_label = Label(btnframe, text= 'Please wait for getting result ready....' )
                    #     loading_label.configure( font = ('Exo 2', 8),bg='#272727', fg='yellow')
                    #     loading_label.place(x= 510 , y= 170)

                        

                    # def loding():
                    #     loding_lb = Label(btnframe, text = "Loading your result please wait...!", bg = '#272727', fg= 'yellow' )
                    #     loding_lb.place(x=510, y=170)

                        

                    #     detect()
              
                    def detect():

                        # i= 52
                            
                        # refile = open('result.txt','w')
                    
                        # refile.write(str(i))
                        # refile.close()
                        

                        result = subprocess.run(command, capture_output= True)

                        # opre = open('reop.txt','w')
                        # opre.write(str(result))
                        # opre.close()

                        if 'mine' or 'Mine' in result : 
                            now = datetime.now()
                            str(now)
                            locations = geocoder.ip('me')
                            latitude = locations.latlng[0]
                            logitude = locations.latlng[1]

                            str(latitude)
                            str(logitude)

                            with open('resultlog.txt','a') as file:
                                file.write(f' Mine Found -- {now} -- Latitude {latitude} -- Logitude {logitude}  ')

                        if result.returncode == 0:
                            messagebox.showinfo("Sucessfully", "Result is ready...!")
                            # loading_label.pack_forget()
                            refile = open('result.txt','r')
                        
                            i = refile.read()
                            i = int(i)
                            m = i 
                            i += 1
                             
                            refile.close()

                            refile = open('result.txt', 'w')

                            refile.write(str(i))
                            refile.close()

                        

                            

                            

                            
                            
                            result_path = 'yolov5\\runs\\detect\\exp' + str(m+1) + '\\'+ file_name
                            original_image = Image.open(result_path)

                            # Resize the image with LANCZOS resampling
                            resized_image = original_image.resize((400, 300), Image.LANCZOS)

                            # Create a PhotoImage object from the resized image
                            img2 = ImageTk.PhotoImage(resized_image)

                            # Create a label and set the image attribute
                            label1img = Label(btnframe, image=img2, bg='white')

                            label1img.image = img2  # Keep a reference to prevent garbage collection
                            label1img.place(x=760, y=30)

                            # result_name = 'Result'+ m+1

                            desti_dec = "Results"
                            dec_path = os.path.join(desti_dec,file_name)
                            copy2(result_path,dec_path)
                        else:
                            messagebox.showinfo('error', 'Something went to wrong please try again!!!')





    def start_live():

        # btnst = Button(btnframe, text= 'Start live', command=lambda: start()).place(x= 50, y = 50)

      
        # def start():
                      
          
        #     refile = open('result.txt','r')
                    
        #     i = refile.read()
        #     i = int(i)
        #     m = i 
        #     i += 1

        #     command = [
        #             'python', 'C:/Users/anike/Desktop/DELTA SEA MINE DETECTOR/yolov5/detect.py',
        #             '--source','0',
        #             '--weights', 'C:\\Users\\anike\\Desktop\\DELTA SEA MINE DETECTOR\\best.pt'
        #         ]
                
        #     refile.close()

        #     refile = open('result.txt', 'w')

        #     refile.write(str(i))
        #     refile.close()

        #     result = subprocess.run(command, capture_output= True)

        #     # opre = open('reop.txt','w')
        #     # opre.write(str(result))
        #     # opre.close()
        #     # for result in mine :

        #     with open('reop.txt''w') as file:
        #         file.write(result)

        #     if 'mine' or 'Mine' in result : 
        #         now = datetime.now()
        #         str(now)
        #         locations = geocoder.ip('me')
        #         latitude = locations.latlng[0]
        #         logitude = locations.latlng[1]

        #         str(latitude)
        #         str(logitude)

        #         with open('reop.txt','a') as file:
        #             file.write(f'\n  Mine Found -- {now} -- Latitude {latitude} -- Logitude {logitude}  ')



        def start():
            refile = open('result.txt', 'r')
            i = int(refile.read())
            m = i
            i += 1
            refile.close()

            command = [
                'python', 'best.pt',
                '--source', '0',
                '--weights', 'detes.py'
            ]

            refile = open('result.txt', 'w')
            refile.write(str(i))
            refile.close()

            # Redirect the standard output to a file
            # with open('reop.txt', 'a') as output_file:
            result = subprocess.run(command, text=True, capture_output= True)

            if 'Mine' in result.stdout or 'Mine' in result.stdout:
                now = datetime.now()
                locations = geocoder.ip('me')
                latitude, longitude = locations.latlng

                with open('resultlog.txt', 'a') as file:

                    
                    file.write(f'\nMine Found -- {now} -- Latitude {latitude} -- Longitude {longitude}\n')

        debtn = Button(btnframe, text="Start live",width=20, command= lambda: start())
        debtn.configure(font=('Exo 2 ',8 ,"bold"),bg="#272727",fg="white")
        debtn.place(x= 550, y= 150)
        video_label = Label(btnframe)

        
            

        

    def video_file():
        video_path = filedialog.askopenfilename(filetypes=[("Video files", "*.mp4;*.avi;*.mkv")])
        video_name = os.path.basename(video_path)
        print(video_name)
        print(video_path)

        

        # player.stop()
        # btn1 = Button(btnframe,text= "play",command= lambda : player.play()).place(x=300, y = 30 )
        # btn1 = Button(btnframe, text= "close", command= lambda: video_label.pack_forget()).pack()

        if video_path :
            f = open('path.txt','w')
            f.write(video_path)
            f.close()



            # btn4 = Button(btnframe, text='Detect', width=20, command = lambda: viddeetct())
            # btn4.configure(font=('Exo 2 ',8 ,"bold"),bg="#272727",fg="white")
            # btn4.place(x = 550, y = 150)
            debtn = Button(btnframe, text="Detect",width=20, command= lambda: viddeetct())
            debtn.configure(font=('Exo 2 ',8 ,"bold"),bg="#272727",fg="white")
            debtn.place(x= 550, y= 150)
            video_label = Label(btnframe)
            
            player = tkvideo(video_path, video_label, loop = 1, size = (400,300))
            video_label.place(x=30 ,y=30 )
            player.play()

            command = [
                        'python', 'detect.py',
                        '--source',video_path,
                        '--weights', 'best.pt'
                     ]


            def viddeetct():

                loading_window = Toplevel(btnframe)
                loading_window.title("Loading...")
                loading_label = Label(loading_window, text="Detecting, please wait...")
                loading_label.pack()

                video_label.pack_forget()  # Hide the original video label


                if subprocess.run(command):
                    messagebox.showinfo("Sucessfully", "Result is ready...!")

                    refile = open('result.txt','r')
                        
                    i = refile.read()
                    i = int(i)
                    m = i 
                    i += 1
                        
                    refile.close()

                    refile = open('result.txt', 'w')

                    refile.write(str(i))
                    refile.close()

                

                    

                    
                    
                    result_path = 'yolov5\\runs\\detect\\exp' + str(m+1) + '\\'+ video_name

                    video_label1 = Label(btnframe)
                    # my_label.pack()
                    player = tkvideo(result_path, video_label1, loop = 1, size = (400,300))
                    video_label1.place(x=760 ,y=30 )
                    player.play()

                    desti_dec = "Results"
                    dec_path = os.path.join(desti_dec,video_name)
                    copy2(result_path,dec_path)

            
                    
                   

                
                    




     


    def upload_file():
        pass




        

                   







    
    home_win.mainloop()






welcomewin.geometry('%dx%d+%d+%d' %(width, height, x, y))
welcomewin.overrideredirect(1)

Frame(welcomewin, width=700, height=250,bg='#272727').place(x=0,y=0)

# lables - show text on the windows

label1 =Label(welcomewin,text="Delta Sea Mine Detector",fg='white',bg='#272727')
label1.configure(font =("Exo 2", 25, "bold")) 
label1.place(x=140,y=40)
 

label2 =Label(welcomewin,text="Loading...",fg='white',bg='#272727')
label2.configure(font =("Calibri", 11)) 
label2.place(x=300,y=150)

label3 =Label(welcomewin,text="Group No: 17 | Project Title : Sea Mine Detection using YOLOv5 | Year : 2023 - 2024 ",fg='white',bg='#272727')
label3.configure(font =("Exo", 8)) 
label3.place(x=150,y=130)




# img insertation....

image_a = ImageTk.PhotoImage(Image.open('c1.png'))
image_b = ImageTk.PhotoImage(Image.open('c2.png'))


# animation logic
for i in range(3):
    l1 = Label(welcomewin,image=image_a,border=0,relief=SUNKEN).place(x=300,y=100)
    l2 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=320,y=100)
    l3 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=340,y=100)
    l4 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=360,y=100)
    welcomewin.update_idletasks()
    time.sleep(0.5)

    l1 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=300,y=100)
    l2 = Label(welcomewin,image=image_a,border=0,relief=SUNKEN).place(x=320,y=100)
    l3 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=340,y=100)
    l4 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=360,y=100)
    welcomewin.update_idletasks()
    time.sleep(0.5)

    l1 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=300,y=100)
    l2 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=320,y=100)
    l3 = Label(welcomewin,image=image_a,border=0,relief=SUNKEN).place(x=340,y=100)
    l4 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=360,y=100)
    welcomewin.update_idletasks()
    time.sleep(0.5)

    l1 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=300,y=100)
    l2 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=320,y=100)
    l3 = Label(welcomewin,image=image_b,border=0,relief=SUNKEN).place(x=340,y=100)
    l4 = Label(welcomewin,image=image_a,border=0,relief=SUNKEN).place(x=360,y=100)
    welcomewin.update_idletasks()
    time.sleep(0.5)



welcomewin.destroy()
home_window()
welcomewin.mainloop()


