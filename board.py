import tkinter as tk
from tkinter import messagebox

root =tk.Tk()
root.title("게시판")

#라벨 클래스 만들기
class label:
    def __init__(self, _text, _padx, _pady, _row, _column):
        self.text =_text
        self.padx = _padx
        self.pady = _pady
        self.row = _row
        self.column = _column
        
    def maker(self):
        label = tk.Label(root, text=self.text, padx=self.padx, pady=self.pady )
        label.grid(row=self.row, column=self.column)
        
root.mainloop()