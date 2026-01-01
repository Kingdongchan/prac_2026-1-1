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
        label.grid(row=self.row, column=self.column, sticky="n")
    
#입력칸 클래스 만들기
class text:
    def __init__(self, _padx, _pady, _width, _height, _row, _column):
        self.padx = _padx
        self.pady = _pady
        self.width = _width
        self.height = _height
        self.row = _row
        self.column = _column
        self.blank = None
        
    def text_maker(self):
        self.blank = tk.Text(root, padx=self.padx, pady=self.pady,  width=self.width, height=self.height)
        self.blank.grid(row=self.row, column=self.column, sticky="s")
        
#버튼 클래스 만들기
class button:
    def __init__(self, _text, _command, _row, _column):
        self.text =_text
        self.command= _command
        self.row = _row
        self.column = _column
        
    def bnt_maker(self):
        btn = tk.Button(root, text=self.text, command=self.command)
        btn.grid(row=self.row, column=self.column)
#저장될 공간
blank = []
#저장 누르면 문서 저장하기
def save():
    save_title = txt1.blank.get("1.0","end-1c")
    save_content = txt2.blank.get("1.0","end-1c")
    
    save_all = {"제목": save_title, "내용": save_content}
    #저장완료 문구
    messagebox.showinfo("저장완료", "저장되었습니다.")
    # 전부 삭제
    txt1.blank.delete("1.0", tk.END)
    txt2.blank.delete("1.0", tk.END)
    
title_label = label("제목: ", 0, 0)
title_label.maker()

txt1 = text(1, 1, 50, 1, 0, 1)
txt1.text_maker()

x_label = label(" ", 1, 0)

in_label2 = label("내용: ", 2, 0)
in_label2.maker()

txt2 = text(0,0, 50, 50, 2, 1)
txt2.text_maker()

btn1 = button("저장", save, 3, 3)
btn1.bnt_maker()

root.mainloop()