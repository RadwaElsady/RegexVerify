import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
from pathlib import Path
from main import epsilon,symbol,union,concat,star,match
from automata import draw_dfa
from matching_tree import trace_match,draw_tree

def parse(text):
    text="".join(text.split())
    for sign in ["U","∪","+"]: text=text.replace(sign,"|")
    text=text.replace("λ","ε").replace("·",".")
    i=0
    def expression():
        nonlocal i
        r=sequence()
        while i<len(text) and text[i]=="|":
            i+=1
            r=union(r,sequence())
        return r
    def sequence():
        nonlocal i
        r=None
        while i<len(text) and text[i] not in "|)":
            if text[i]==".":
                if r is None: raise ValueError("Invalid concatenation")
                i+=1
                if i>=len(text) or text[i] in ".|)*": raise ValueError("Invalid concatenation")
            c=text[i]
            i+=1
            if c=="(":
                p=expression()
                if i>=len(text) or text[i]!=")": raise ValueError("Missing closing bracket")
                i+=1
            elif c=="ε": p=epsilon()
            elif c.isalnum(): p=symbol(c)
            else: raise ValueError("Invalid symbol: "+c)
            while i<len(text) and text[i]=="*":
                p=star(p)
                i+=1
            r=p if r is None else concat(r,p)
        if r is None: raise ValueError("Missing expression")
        return r
    if not text: raise ValueError("Enter a regular expression")
    r=expression()
    if i!=len(text): raise ValueError("Invalid regular expression")
    return r

def get_input():
    r=parse(regex.get())
    s=word.get()
    if s in ["ε","λ"]: s=""
    if len(s)>30: raise ValueError("Maximum input length is 30")
    return r,s

def analyze():
    try:
        r,s=get_input()
        accepted=match([r],s)
        result.config(text="ACCEPTED" if accepted else "REJECTED",fg=GREEN if accepted else RED)
    except (ValueError,RecursionError) as e:
        result.config(text="ERROR",fg=RED)
        messagebox.showerror("Error",str(e))

def visualize(tree):
    window=None
    try:
        r,s=get_input()
        window=tk.Toplevel(root)
        window.title("Matching Tree" if tree else "DFA Visualizer")
        window.geometry("1000x650")
        window.configure(bg=BG)
        tk.Label(window,text="Matching Tree" if tree else "DFA Visualizer",bg=BG,fg=GREEN,font=("Segoe UI",24,"bold")).pack(pady=12)
        frame=tk.Frame(window,bg=BG)
        frame.pack(fill="both",expand=True)
        canvas=tk.Canvas(frame,bg="#F4F2E9" if tree else BG,highlightthickness=0)
        vertical=tk.Scrollbar(frame,command=canvas.yview)
        horizontal=tk.Scrollbar(frame,orient="horizontal",command=canvas.xview)
        vertical.pack(side="right",fill="y")
        horizontal.pack(side="bottom",fill="x")
        canvas.config(yscrollcommand=vertical.set,xscrollcommand=horizontal.set)
        canvas.pack(fill="both",expand=True)
        window.update_idletasks()
        if tree:
            nodes,accepted=trace_match(r,s)
            draw_tree(canvas,nodes)
        else: draw_dfa(canvas,r,s)
        tk.Label(window,text=f"Expression: {regex.get()}   |   String: {s or 'ε'}",bg=BG,fg=GREEN,font=("Consolas",11)).pack(pady=10)
    except (ValueError,RecursionError) as e:
        if window is not None: window.destroy()
        messagebox.showerror("Error",str(e))

def verify():
    try:
        path=Path(__file__).with_name("verification.py")
        data=subprocess.run([sys.executable,str(path)],capture_output=True,text=True,timeout=30)
        if data.returncode!=0: messagebox.showerror("Verification Error",data.stderr)
        else: messagebox.showinfo("Verification Results",data.stdout)
    except Exception as e: messagebox.showerror("Error",str(e))

BG,GREEN,PANEL,RED="#101820","#56CBB5","#1D2A36","#FF7777"
root=tk.Tk()
root.title("RegexVerify")
root.geometry("760x590")
root.configure(bg=BG)

def label(text,size=12):
    tk.Label(root,text=text,bg=BG,fg=GREEN,font=("Segoe UI",size)).pack(pady=5)

def entry():
    e=tk.Entry(root,bg=PANEL,fg="white",insertbackground="white",font=("Consolas",16),relief="flat",justify="center")
    e.pack(fill="x",padx=50,ipady=9)
    return e

label("RegexVerify.",32)
label("FORMAL LANGUAGE ANALYSIS",10)
label("Regular Expression")
regex=entry()
label("Input String")
word=entry()
buttons=tk.Frame(root,bg=BG)
buttons.pack(pady=20)
for text,command in [("Analyze",analyze),("Matching Tree",lambda:visualize(True)),("DFA",lambda:visualize(False)),("Verification",verify)]:
    tk.Button(buttons,text=text,command=command,bg=GREEN,fg=BG,relief="flat",cursor="hand2",font=("Segoe UI",10,"bold"),padx=15,pady=10).pack(side="left",padx=5)
result=tk.Label(root,text="Ready to analyze",bg=PANEL,fg=GREEN,font=("Segoe UI",26,"bold"))
result.pack(fill="x",padx=50,ipady=25,pady=10)

def reset_result(event):
    result.config(text="Ready to analyze",fg=GREEN)

regex.bind("<KeyRelease>",reset_result)
word.bind("<KeyRelease>",reset_result)
label("Yi's Matching Algorithm",11)
label("Radwa Ahmed | CS311",10)
root.bind("<Return>",lambda event:analyze())
regex.focus_set()
root.mainloop()
