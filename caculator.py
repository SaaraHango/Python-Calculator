import tkinter #graphival user interface library 

#set up my calculator, this is  a 2D list, and in there, there are 5 othe lists

button_values = [
    ["AC", "+/-", "%", "/"], 
    ["7", "8", "9", "x"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "", "="]
]

right_symbols = ["/", "x", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

#looked up the colour of a basic calculator on SchemeColor 
#next we take the hexadecimal for each color 
#declare as a string
 
row_count = len(button_values) #5
column_count = len(button_values[0]) #4

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

#window setup
window = tkinter.Tk() #create the window 
window.title("Calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("Arial)", 45), background= color_black, foreground= color_white)
window.mainloop()
