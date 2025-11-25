
def upload_image():
        file_path = filedialog.askopenfilename(filetypes = [('Jpg Files', '*.jpg')])
        
        if file_path:
            # Print the absolute path of the selected file
            print(f"The file is located at: {os.path.abspath(file_path)}")

            # Ask the user if they want to copy the file to a directory
            # copy_choice = tk.messagebox.askyesno("Copy File", "Do you want to copy this file to a directory?")

            # if copy_choice:
                # Ask the user to select a directory to copy the file to
            destination_directory = 'C:\\Users\\HP\\Downloads\\DELTA SEA MINE DETECTOR\\DELTA SEA MINE DETECTOR\\User_data'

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
                        'python', 'C:\\Users\\HP\\Downloads\\DELTA SEA MINE DETECTOR\\DELTA SEA MINE DETECTOR\\detes.py',
                        '--source', path,
                        '--weights', 'C:\\Users\\HP\\Downloads\\DELTA SEA MINE DETECTOR\\DELTA SEA MINE DETECTOR\\best.pt'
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
