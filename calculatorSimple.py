import tkinter

buttons_Dimensions = [
    ["AC", "+/-", "%", "+"],
    ["1", "2", "3", "-"],
    ["4", "5", "6", "x"],
    ["7", "8", "9", "÷"],
    ["0", ".", "√", "="],
]

Horizontal_Symbols = ["AC", "+/-", "%"] #Symbols to appear on the screen 
Vertical_Symbols = ["+", "-", "x","÷", "="]

Row_Count = len(buttons_Dimensions) #5
Column_Count = len (buttons_Dimensions [0]) #4

#Colours
Clor_one_mustard = "#FF9500"
Clor_two_darkgray = "#1C1C1C"
Clor_three_midgray = "#505050"
Clor_two_blue = "#0000FF"
Clor_five_white = "white"
Clor_six_red = "#FF0000"

#Creat Window
Window = tkinter.Tk () #Creates the window
Window.title("Calculator")
Window.resizable(False, False)

OuterFrame = tkinter.Frame(Window)
Labels = tkinter.Label(OuterFrame, text ="0", font =("Arial", 45), background = Clor_two_darkgray, 
                       foreground = Clor_five_white, anchor="e", width= Column_Count)


Labels.grid(row=0, column=0, columnspan= Column_Count, sticky="we")

for row in range(Row_Count):
    for column in range(Column_Count):
       value = buttons_Dimensions [row][column]
       button = tkinter.Button(OuterFrame, text=value, font=("Arial", 30),
                               width =Column_Count -1, height=1,
                               command=lambda value=value: button_touched(value))
       
       if value in Horizontal_Symbols:
           button.config (foreground=Clor_two_darkgray, background =Clor_one_mustard)
       elif value in Vertical_Symbols:
           button.config (foreground= Clor_five_white, background=Clor_two_blue)
           if value == "=":
               button.config (foreground=Clor_two_darkgray, background =Clor_six_red)
       else:
           button.config (foreground=Clor_five_white, background=Clor_three_midgray)
       button.grid(row=row+1,column=column)
    
OuterFrame.pack ()
A = "0"
operator =None
B = None

def clear_all ():
    global A, B, operator 
    A = "0"
    operator =None
    B = None
    
def delete_point_zero (num):
    if num % 1 == 0:
      num = int(num)
    return str(num)  
def button_touched (value):
    global Vertical_Symbols, Horizontal_Symbols, Labels, A, B, operator
    
    if value in Vertical_Symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = Labels["text"]
                numA = float (A)
                numB = float (B)
                
                if operator == "+":
                    Labels["text"] = delete_point_zero (numA + numB)
                elif operator == "-":
                    Labels["text"] = delete_point_zero (numA - numB)
                elif operator == "x":
                    Labels["text"] = delete_point_zero (numA * numB)
                elif operator == "÷":
                    Labels["text"] = delete_point_zero (numA / numB)
                    
                clear_all()
        elif value in "+-x÷":
            if operator is None:
                A = Labels ["text"]
                Labels["text"] = "0"
                B = "0"
                
            operator = value
            
            
    elif value in Horizontal_Symbols:
        if value == "AC":
            clear_all ()
            Labels ["text"]="0" 
           
        elif value == "+/-":
            result = float(Labels["text"]) * -1
            Labels ["text"] = delete_point_zero(result)
        elif value == "%":
            result = float (Labels["text"]) / 100
            Labels ["text"] = delete_point_zero(result)
    else: 
        if value == ".":
            if value not in Labels ["text"]:
                Labels ["text"] += value
        
        elif value in "0123456789":
            if Labels ["text"]=="0":
                Labels ["text"] = value
            else:
                Labels["text"] += value
Window.update()
window_width = Window.winfo_width()
window_height = Window.winfo_height()
screen_width = Window.winfo_screenwidth()
screen_height = Window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

Window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

Window.mainloop() 