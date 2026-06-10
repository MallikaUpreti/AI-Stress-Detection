import tkinter as tk
from tkinter import messagebox
import tkinter.ttk as ttk

import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

sys.path.append(os.path.join(BASE_DIR, "..", "database"))
sys.path.append(BASE_DIR)

from db import init_db, save_record, get_history
from predictor import predict, get_recommendation


class StressApp:

    def __init__(self, root):

        init_db()

        self.root = root

        root.title("AI Stress Detection System")

        root.geometry("600x600")

        root.configure(bg="#f4f6f8")

        style = ttk.Style()

        style.theme_use("clam")

        main_frame = tk.Frame(root,
                              bg="white",
                              padx=30,
                              pady=30,
                              bd=1,
                              relief="solid")

        main_frame.place(relx=0.5,
                         rely=0.5,
                         anchor="center")

        title = tk.Label(main_frame,
                         text="AI Stress Detection",
                         font=("Segoe UI", 18, "bold"),
                         bg="white")

        title.grid(row=0,
                   column=0,
                   columnspan=2,
                   pady=10)

        labels = [
            "Sleep Hours",
            "Work Hours",
            "Screen Time",
            "Exercise Hours",
            "Social Interaction",
            "Caffeine Intake"
        ]

        self.entries = []

        for i, text in enumerate(labels):

            label = tk.Label(main_frame,
                             text=text,
                             bg="white",
                             font=("Segoe UI", 11))

            label.grid(row=i+1,
                       column=0,
                       pady=5,
                       sticky="w")

            entry = ttk.Entry(main_frame,
                              width=25)

            entry.grid(row=i+1,
                       column=1,
                       pady=5)

            self.entries.append(entry)

        predict_btn = tk.Button(main_frame,
                                text="Predict Stress",
                                bg="#2ecc71",
                                fg="white",
                                font=("Segoe UI", 11, "bold"),
                                width=20,
                                command=self.predict_stress)

        predict_btn.grid(row=8,
                         column=0,
                         columnspan=2,
                         pady=10)

        history_btn = tk.Button(main_frame,
                                text="View History",
                                bg="#3498db",
                                fg="white",
                                font=("Segoe UI", 11, "bold"),
                                width=20,
                                command=self.show_history)

        history_btn.grid(row=9,
                         column=0,
                         columnspan=2,
                         pady=5)

        self.result_label = tk.Label(main_frame,
                                     text="",
                                     bg="white",
                                     font=("Segoe UI", 12),
                                     justify="left")

        self.result_label.grid(row=10,
                               column=0,
                               columnspan=2,
                               pady=15)

    def predict_stress(self):

        try:

            values = [float(entry.get()) for entry in self.entries]

            level = predict(values)

            recommendation = get_recommendation(level)

            self.result_label.config(text=recommendation)

            save_record(values, level)

        except:

            messagebox.showerror("Error",
                                 "Enter valid numbers")

    def show_history(self):

        window = tk.Toplevel(self.root)

        window.title("Stress History")

        window.geometry("800x400")

        columns = (
            "Sleep",
            "Work",
            "Screen",
            "Exercise",
            "Social",
            "Caffeine",
            "Stress",
            "Date"
        )

        tree = ttk.Treeview(window,
                            columns=columns,
                            show="headings")

        for col in columns:

            tree.heading(col,
                         text=col)

            tree.column(col,
                        width=100,
                        anchor="center")

        data = get_history()

        for row in data:

            tree.insert("", "end", values=row)

        tree.pack(fill="both",
                  expand=True)
