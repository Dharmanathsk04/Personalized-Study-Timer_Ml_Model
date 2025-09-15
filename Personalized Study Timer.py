import tkinter as tk
from tkinter import messagebox

from sklearn.neighbors import KNeighborsClassifier

X=[[6,7],[5,6],[8,8],[4,5],[7,7]]
y=['Medium','Short','Long','Short','Medium']

model=KNeighborsClassifier()
model.fit(X,y)

def predict_study():
    sleep=int(sleep_entry.get())
    concentration=int(con_entry.get())

    prediction=model.predict([[sleep,concentration]])[0]

    messagebox.showinfo("Prediction",f"Recommended study duration: {prediction}")

root=tk.Tk()
root.title("Personalized Study Timer")

tk.Label(root,text="Hours Slept:").pack()
sleep_entry=tk.Entry(root); sleep_entry.pack()

tk.Label(root,text="Concentration Level (1-10):").pack()
con_entry=tk.Entry(root); con_entry.pack()

tk.Button(root,text="Predict",command=predict_study).pack()
root.mainloop()
