import tkinter as tk
from tkinter import messagebox 
# Makes the screen window 
screentk=tk.Tk()
screentk.title("Essay maker!")
screentk.geometry("500x500")
screentk.configure(bg="black")
# Makes the text user input thingy and a label above
label1=tk.Label(screentk, text="Write essay here:")
label1.configure(bg="black", fg="white")
label1.pack(padx=20, pady=5)
textinput=tk.Text(screentk, height=10)
textinput.configure(bg="#0E0E0E", fg="#FFFFFF", font=("Arial", 14))
textinput.pack(padx=50, pady=10)
userinput=textinput.get("1.0", tk.END)

# Makes the SECOND text user input thingy which will be the file name.
label2=tk.Label(screentk, text="Write your essay name here:")
label2.configure(bg="black", fg="white")
label2.pack(padx=20, pady=5)
textinputfile=tk.Entry(screentk)
textinputfile.configure(bg="#0E0E0E", fg="#FFFFFF", font=("Arial", 8))
textinputfile.pack(padx=20, pady=25)
# Duhh...
def stringcount(s):
 sc1=len(s)
 return sc1-1
stringcount(userinput)
def wordcount(sw):
 sw1=len(sw.split())
 return sw1


 # Shows texts for when the button is clicked
def showtext():
 userinput=textinput.get("1.0", tk.END)
 userinputfile=textinputfile.get()
 window1=tk.Toplevel(screentk)
 window1.geometry("500x600")
 windowtext=tk.Label(window1, text=userinput, wraplength=400)
 windowtext.pack()
 count=stringcount(userinput)


 character_count=("Total letter count:", count)
 windowtext2=tk.Label(window1, text=character_count, wraplength=400)
 windowtext2.pack(padx=20, pady=5)


 wordcounts=wordcount(userinput)
 wordcountsa=("Total word count:", wordcounts)
 windowtext3=tk.Label(window1, text=wordcountsa, wraplength=400)
 windowtext3.pack(padx=20, pady=3)

 userinputfile1 = userinputfile + ".txt"
 with open(userinputfile1, "w", encoding="UTF-8") as file:
  file.write(userinput)
# And finally, this one makes the button.
buttoninput=tk.Button(screentk, text="Click me to publish it as a txt file!", command=showtext)
buttoninput.configure(bg="black", fg="white")
buttoninput.pack(padx=20, pady=20)
screentk.mainloop()
