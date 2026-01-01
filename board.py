import tkinter as tk
from tkinter import messagebox

root =tk.Tk()
root.title("게시판")

#라벨 클래스 만들기
class label:
    def __init__(self, _text, _row, _column):
        self.text =_text
        self.row = _row
        self.column = _column
        
    def maker(self):
        label = tk.Label(root, text=self.text)
        label.grid(row=self.row, column=self.column)
    
#입력칸 클래스 만들기
class entry:
    def __init__(self, _text, _width, _height, _row, _column):
        self.text =_text
        self.width = _width
        self.height = _height
        self.row = _row
        self.column = _column
        
    def maker(self):
        ent = tk.Entry(root, root, text=self.text, width=self.width, height=self.height)
        ent.grid(row=self.row, column=self.column)
        
title_label = label("제목: ", 0, 0)
title_label.maker()

in_label2 = label("내용: ", 1, 0)
in_label2.maker()
root.mainloop()