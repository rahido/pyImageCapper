# Desktop Gifer
# v0.4 : added a basic screenshot to clipboard as bmp
# v. 0.4

# Reference for screenshot to clipboard
# Use Python to copy pictures to the clipboard
# Clay 2020-10-30 Python
# https://clay-atlas.com/us/blog/2020/10/30/python-en-pillow-screenshot-copy-clipboard/
# ..Who referenced
# https://stackoverflow.com/questions/41748280/python-pillow-how-to-take-a-screenshot-of-the-screen-or-turn-text-into-an-image
# https://stackoverflow.com/questions/11063458/python-script-to-copy-text-to-clipboard

# UI - tkinter
from asyncio.windows_events import NULL
import tkinter as tk
from tkinter import Label, filedialog, PhotoImage

# Image grabber
# from PIL import Image, ImageGrab
from PIL import Image, ImageGrab


import os


mainBgColor = "#263D42"
optsBg = "#f1f1aa"

settingspath = "./pygiferSettingser/"
# UI CONTROL:
#global giferWindow ( mainUI() )

# 00.
# SETTINGS - VARIABLES: varControl ( SettingsControl() )


# Settings control class
class SettingsControl:
    def __init__(self):
        self.oppath = "./"
        self.filename = ""
        self.imgformat = "jpg"
        self.winsize = "256x256"

        #ASD
        self.minimizestart = False

    def loadDefaults(self):
        print("loading defaults")
        defaults_file = "./Defaults.txt"

        # default values before fetching from file
        dfs = ""
        
        if os.path.isfile(defaults_file):
            with open(defaults_file, 'r') as f:
                dfs = f.read()
            if len(dfs) > 0:
                dfs = dfs.replace("\n","")
                dfs = dfs.split(";/SGDefaults/;")
                for d in dfs:
                    if d.strip():
                        if "oppath" == d.split(";//;")[0]:
                            self.oppath = d.split(";//;")[1]
                        
                        elif "imgformat" == d.split(";//;")[0]:
                            imgformat = d.split(";//;")[1]
                            try:
                                self.imgformat = imgformat
                            except:
                                pass
                        elif "winsize" == d.split(";//;")[0]:
                            winsize = d.split(";//;")[1]
                            try:
                                self.winsize = winsize
                            except:
                                pass
                        elif "minimizestart" == d.split(";//;")[0]:
                            minstarts = d.split(";//;")[1]
                            if minstarts.lower() == "true":
                                self.minimizestart = True
                            
        print("Loaded defaults")
    
    def saveDefaults(self):
        textcontent = ""
        sep = ";/SGDefaults/;\n"


        textcontent += "oppath" + ";//;" + self.oppath + sep

        textcontent += "imgformat" + ";//;" + str(self.imgformat) + sep
        textcontent += "winsize" + ";//;" + str(self.winsize) + sep
        
        textcontent += "minimizestart" + ";//;" + str(self.minimizestart) + sep

        with open('./Defaults.txt','w') as f:
            f.write(str(textcontent))




# window size
def setSize():
    size_str = varControl.winsize
    x,y = 256,256
    try:
        if "x" in size_str:
            xy = size_str.split("x")
            x,y = int(xy[0]),int(xy[1])
    except:
        pass
    geo_str = str(x)+"x"+str(y)
    root.geometry(geo_str)
    




# Bounds
def getBounds():
    root.update()
    geom = root.winfo_geometry() # example "500x300+208+208"   <-- w,h,x,y
    print("geom",geom)
    wh = geom.split("+")[0] # "500x300"
    loc = geom.replace(wh,"") # "+208+208"
    w,h = int(wh.split("x")[0]), int(wh.split("x")[1])
    x,y = int(loc.split("+")[1]), int(loc.split("+")[2])

    paddington = 30

    leftpad = 8
    labelbar = 30
    x1,x2 = x+leftpad + paddington, x+w+leftpad - paddington
    y1,y2 = y+labelbar + paddington, y+h+labelbar - paddington
    bounds = (x1, y1, x2, y2)
    return bounds

# 2.a
# Grab an image from desktop
def grabOne():
    new_img = ImageGrab.grab(bbox=getBounds(), include_layered_windows=True, all_screens=True)
    outputpath = varControl.oppath
    if not len(outputpath.strip()) > 0:
        outputpath = './temps/'
    saveOne(new_img,outputpath)
    print("Grab: Done")

# 2.b
# Save a grabbed image
def saveOne(new_img,outputpath):
    # Save image
    print("Saving image")
    img_format = "jpg"
    if os.path.isdir(outputpath):
        filename = varControl.filename.strip()
        if not len(filename) > 0:
            filename = "T_NewImage"
        imgformat = varControl.imgformat
        if not len(imgformat) > 0:
            imgformat = "jpg"
        varControl.filename
        img_path = outputpath + filename + "." + imgformat
        new_img.save(img_path)
        msg = "Saved: "+img_path
        print(msg)
        root.update()
        giferWindow.setInfoText(msg,0)

        openInExplorer()
    else:
        print("Save: Folder",outputpath,"not found")


def openInExplorer():
    cmdtopath = "start " + os.path.abspath(varControl.oppath)
    os.system(cmdtopath)


# Options
def toggleOpts():
    
    giferWindow.button_opts.showing = not giferWindow.button_opts.showing

    if giferWindow.button_opts.showing:
        giferWindow.button_opts.config(bg="yellow",fg='black')
        
        giferWindow.optsframe.pack(fill="both",expand=True)

    else:
        giferWindow.button_opts.config(bg=mainBgColor,fg='white')
        giferWindow.optsframe.pack_forget()
# Main buttons visibility
def mainButtonsVisible(tostate):
    if tostate == False:
        for b in giferWindow.mainbuttons:
            #giferWindow.mainbuttons[] = [button_opts,imggrab,toggletp,button_quit]
            b.place_forget()
            giferWindow.button_opts.place_forget()
    else:
        for b in giferWindow.mainbuttons:
            b.place(relx=b.relx,rely=b.rely,anchor=b.ankkuri)
            giferWindow.button_opts.place(x=giferWindow.button_opts.xval,rely=giferWindow.button_opts.rely,anchor=giferWindow.button_opts.ankkuri)

# UI 
class mainUI:
    def __init__(self):
        self.setupRoot()
        self.path = " ... "
        self.infotext = None
        
        self.bgtp = False
        self.optsframe = None
        self.button_opts = None

        self.maincanvas = self.setupCanvas()

        
    def setupRoot(self):
        root.title('Screen Giffer')
        root.geometry("500x300")
        #root.iconbitmap('d:/zOmat työt/tKinter/AppOpener2/tk.ico') #If not in same folder as py
        
        # Icon
        if os.path.isfile(settingspath+'pyGiferIcon256.png'):
            _icon = PhotoImage(file=settingspath+'pyGiferIcon256.png') 
            root.iconphoto(True,_icon) 
            #root.icon = _icon


    def setupCanvas(self):
                
        # Canvas BG
        maincanvas = tk.Canvas(root,bg=mainBgColor)
        maincanvas.pack(fill="both",expand=True)

        # Inside Frame (#f1f1f1 will turned to transparent at the end of this file)
        whiteframe = tk.Frame(maincanvas, bg="#f1f1f1",highlightthickness=0,bd=0)
        #frame.place(relwidth=0.8,relheight=0.8,relx=0.1,rely=0.1)
        whiteframe.pack(padx=30,pady=30,fill='both',expand=True)

        bottom_frame = tk.Frame(maincanvas,bg=optsBg)
        bottom_frame.place(rely=1,relwidth=1,height=28,anchor="sw")


        button_opts = tk.Button(bottom_frame,fg='white', bg=mainBgColor,padx=10,pady=2,text="OPTS",command=lambda:toggleOpts())
        button_opts.showing = False
        button_opts.pack(side="left")
        # button_opts.place(x=3,rely=1,anchor="sw")

        optsframe = tk.Frame(whiteframe,bg=optsBg)
        optsframe.pack(fill="both",expand=True)
        optsframe.pack_forget()

        # Options' Frame and buttons To class components
        self.optsframe = optsframe
        self.button_opts = button_opts
         

        def allOpts():
            def promptNewValues(title):
                def SaveThis():
                    if len(textentry.get()) > 0:
                        print("textentry.get()",textentry.get())
                        
                        if title == "IMAGEFORMAT":
                            try:
                                imgf = textentry.get().strip()
                                if "." in imgf:
                                    imgf = imgf.replace(".","")
                                if "\'" in imgf:
                                    imgf = imgf.replace("\'","")
                                if '\"' in imgf:
                                    imgf = imgf.replace('\"','')

                                varControl.imgformat = imgf
                                t3_info2.config(text=varControl.imgformat)
                            except Exception as e:
                                print("NO NO NOOO",e)
                                pass
                            
                        if title == "WINSIZE":
                            try:
                                winsize = textentry.get().strip()
                                if "x" in winsize:
                                    if "\'" in winsize:
                                        winsize = winsize.replace("\'","")
                                    if '\"' in winsize:
                                        winsize = winsize.replace('\"','')
                                    varControl.winsize = winsize
                                    t4_info2.config(text=varControl.winsize)
                                else:
                                    t = "Win size format: '256x256'"
                                    self.setInfoText(t,2)
                                    print(t)
                            except Exception as e:
                                print("NO NO NOOO",e)
                                pass
                    else:
                        print("EMPTYYY ENTRYRYY")

                    prompottaja.destroy()

                def CancelThis():
                    prompottaja.destroy()
                prompottaja = tk.Toplevel()
                prompottaja.title("Muuta Oletusarvoa "+title)
                w,h = 400, 300
                rootgeom = root.winfo_geometry()
                x,y = int( int(rootgeom.split("+")[1]) + root.winfo_width()/2 ) , int( int(rootgeom.split("+")[2]) + root.winfo_height()/2 )
                prompottaja.geometry(str(w)+"x"+str(h)+"+"+str(x)+"+"+str(y))


                infolbl = Label(prompottaja)
                infolbl.pack(pady=(5))

                _infot = "Muuta "+title
                if title == "IMAGEFORMAT":
                    _infot = _infot + str(" - (esim 'jpg')")
                if title == "WINSIZE":
                    _infot = _infot + str(" - (esim '256x256')")
                infotxt = Label(infolbl,text=_infot)
                infotxt.pack(pady=(5))

                textentry = tk.Entry(infolbl)
                textentry.pack(pady=(5),side="right")

                save_b = tk.Button(prompottaja,text="Tallenna", command=lambda:SaveThis())
                save_b.pack(pady=(5))

                cancel_b = tk.Button(prompottaja,text="Peruuta", command=lambda:CancelThis())
                cancel_b.pack(pady=(5))
            
            def promptNewPath():
                oldpath = varControl.oppath
                folder = ""
                if not os.path.isdir(oldpath):
                    oldpath = './'
                folder = filedialog.askdirectory(initialdir=oldpath, title="Valitse Tallennuspaikka") 

                if folder is None or len(str(folder)) == 0:
                    print("Is noneee")
                    return
                else:
                    varControl.oppath = folder
                    t1_info2.config(text=varControl.oppath)

            def toggleBool(title,b):
                print("Toggle Bool:",title)
                if title == "MINIMIZESTART":
                    varControl.minimizestart = not varControl.minimizestart
                    if varControl.minimizestart == True:
                        b.config(bg="yellow")
                    else:
                        b.config(bg=optsBg)

            
            # oppath;//;./
            # imgformat;//;jpg
            # winsize;//;256x256

            # Output path
            t1_holder = Label(optsframe,bg=optsBg,text="")
            t1_holder.pack(padx=50)
            t1_info = Label(t1_holder,bg=optsBg,text="oppath")
            t1_info.pack(padx=20,side = "left")
            t1_b= tk.Button(t1_holder,bg=optsBg,text="./",
                command=lambda:promptNewPath())
            t1_b.pack(padx=20,side = "right")
            t1_info2= Label(t1_holder,bg=optsBg,text=varControl.oppath)
            t1_info2.pack(padx=20,side = "right")


            


            # image format
            t3_holder = Label(optsframe,bg=optsBg,text="")
            t3_holder.pack(padx=50)
            t3_info = Label(t3_holder,bg=optsBg,text="imgformat")
            t3_info.pack(padx=20,side = "left")
            t3_b= tk.Button(t3_holder,bg=optsBg,text="./",
                command=lambda:promptNewValues("IMAGEFORMAT"))
            t3_b.pack(padx=20,side = "right")
            t3_info2= Label(t3_holder,bg=optsBg,text=varControl.imgformat)
            t3_info2.pack(padx=20,side = "right")


            # win size
            t4_holder = Label(optsframe,bg=optsBg,text="")
            t4_holder.pack(padx=50)
            t4_info = Label(t4_holder,bg=optsBg,text="winsize")
            t4_info.pack(padx=20,side = "left")
            t4_b= tk.Button(t4_holder,bg=optsBg,text="./",
                command=lambda:promptNewValues("WINSIZE"))
            t4_b.pack(padx=20,side = "right")
            t4_info2= Label(t4_holder,bg=optsBg,text=varControl.winsize)
            t4_info2.pack(padx=20,side = "right")

            #setAppVisibility
            t6_holder = Label(optsframe,bg=optsBg,text="")
            t6_holder.pack(padx=50)
            t6_info = Label(t6_holder,bg=optsBg,text="Minimize at start")
            t6_info.pack(padx=20,side = "left")
            t6_b= tk.Button(t6_holder,bg=optsBg,text="./",
                command=lambda:toggleBool("MINIMIZESTART",t6_b)) 
            t6_b.pack(padx=20,side = "right") 
            if varControl.minimizestart == True:
                 t6_b.config(bg="yellow")

        allOpts()



        # info text
        infotext = Label(maincanvas, text=" ",font=("Arial 12"),fg="white",bg=mainBgColor)
        infotext.place(relx=0.14,y=2,anchor="nw")
        self.infotext = infotext

        # Image grabber
        imggrab = tk.Button(bottom_frame,text="SAVE",padx=10,pady=2,
        fg="white",bg=mainBgColor,command= lambda: grabOne())
        #imggrab.place(relx=0.5,rely=1,anchor="se")
        imggrab.pack(side="left")

 
        # Output File name
        
        filename_str = tk.StringVar()
        def onFilenameChanged(*args):
            newname = filename_str.get().strip()
            if len(newname) == 0:
                newname = "Newimage"
            if not "T_" in newname:
                newname = "T_" + newname
            varControl.filename = newname
        filename_str.trace_add("write", onFilenameChanged)
        t2_e = tk.Entry(bottom_frame, textvariable=filename_str)
        t2_e.pack(padx=20,side = "left", expand=True, fill="x")

        # Exit button
        button_quit = tk.Button(bottom_frame,text="Exit",padx=10,pady=2,
        fg="white",bg=mainBgColor,command=root.quit)
        #button_quit.place(relx=0.5,rely=1,anchor="sw")
        button_quit.pack(side="right")

        # Win Size
        button_size = tk.Button(bottom_frame,fg='white', bg=mainBgColor,padx=10,pady=2,text="SET SIZE",command=lambda:setSize())
        #button_size.place(relx=1,rely=1,anchor="se")
        button_size.pack(side="right")

        return maincanvas

    def setInfoText(self,t,successful):
        if self.infotext != None:
            clr = "white"
            if successful == 0:
                clr = "grey"
            if successful == 2:
                clr = "red"
            self.infotext.config(text=t, fg=clr)

    def getUIGeometry(self):        
        return self.maincanvas.winfo_geometry()


# Main set up
root = tk.Tk()
varControl = SettingsControl()  
varControl.loadDefaults()
giferWindow = mainUI()

root.wm_attributes("-transparentcolor", "#f1f1f1")
# Run main loop 
root.mainloop()

# Actions when app is closed
varControl.saveDefaults()

# tip. Use some web Gif Optimizer for smaller size