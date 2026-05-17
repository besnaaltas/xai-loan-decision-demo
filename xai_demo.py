import tkinter as tk
from tkinter import ttk
import time

def run_ai_decision():
    run_button.config(state="disabled")
    progress['value'] = 0
    status_label.config(text="Analyzing customer profile...", fg="#1a73e8")
    result_frame.pack_forget() 
    root.update()

    for i in range(1, 11):
        time.sleep(0.15)
        progress['value'] = i * 10
        root.update()

    try:
        income = float(income_entry.get())
        credit_score = float(score_entry.get())
        debt = float(debt_entry.get())
    except ValueError:
        status_label.config(text="Error: Please enter valid numbers!", fg="red")
        run_button.config(state="normal")
        return

    reasons = []
    ai_confidence = 100

    if income < 3000:
        reasons.append("• Low Income: Monthly income is below the safety threshold ($3,000).")
        ai_confidence -= 25
    if credit_score < 600:
        reasons.append("• Low Credit Score: Risky financial history (Below 600).")
        ai_confidence -= 35
    if debt > 2500:
        reasons.append("• High Debt: Existing debt-to-income ratio is critically high.")
        ai_confidence -= 30

    ai_confidence = max(15, ai_confidence)

    status_label.config(text="Analysis Complete.", fg="green")
    
    for widget in result_frame.winfo_children():
        widget.destroy()

    if len(reasons) > 0:
        # RED 
        result_frame.config(bg="#fce8e6", highlightbackground="#ea4335", highlightthickness=2)
        
        dec_title = tk.Label(result_frame, text="DECISION: LOAN REJECTED", font=("Arial", 14, "bold"), bg="#fce8e6", fg="#c5221f")
        dec_title.pack(anchor="w", padx=10, pady=5)
        
        conf_title = tk.Label(result_frame, text=f"AI Confidence Score: {ai_confidence}%", font=("Arial", 11, "italic"), bg="#fce8e6", fg="#5f6368")
        conf_title.pack(anchor="w", padx=10, pady=2)

        xai_heading = tk.Label(result_frame, text="XAI Explanation (Why did the AI reject?):", font=("Arial", 11, "bold"), bg="#fce8e6", fg="#3c4043")
        xai_heading.pack(anchor="w", padx=10, pady=(10, 5))

        for r in reasons:
            lbl = tk.Label(result_frame, text=r, font=("Arial", 10), bg="#fce8e6", fg="#3c4043", justify="left")
            lbl.pack(anchor="w", padx=20, pady=2)
    else:
        # ONAY 
        result_frame.config(bg="#e6f4ea", highlightbackground="#34a853", highlightthickness=2)
        
        dec_title = tk.Label(result_frame, text="DECISION: LOAN APPROVED", font=("Arial", 14, "bold"), bg="#e6f4ea", fg="#137333")
        dec_title.pack(anchor="w", padx=10, pady=5)
        
        conf_title = tk.Label(result_frame, text=f"AI Confidence Score: 95%", font=("Arial", 11, "italic"), bg="#e6f4ea", fg="#5f6368")
        conf_title.pack(anchor="w", padx=10, pady=2)

        xai_heading = tk.Label(result_frame, text="XAI Explanation:", font=("Arial", 11, "bold"), bg="#e6f4ea", fg="#3c4043")
        xai_heading.pack(anchor="w", padx=10, pady=(10, 5))
 
        success_lbl = tk.Label(result_frame, text="• All metrics meet or exceed the financial safety parameters.", font=("Arial", 10), bg="#e6f4ea", fg="#3c4043")
        success_lbl.pack(anchor="w", padx=20, pady=2)

    result_frame.pack(fill="x", padx=20, pady=15)
    run_button.config(state="normal")

root = tk.Tk()
root.title("Explainable AI (XAI) - Loan Decision Demo")
root.geometry("550x650")
root.configure(bg="#f8f9fa")

title_label = tk.Label(root, text="Explainable AI Loan Decision System", font=("Arial", 16, "bold"), bg="#f8f9fa", fg="#202124")
title_label.pack(pady=20)

input_frame = tk.LabelFrame(root, text=" Customer Financial Profile ", font=("Arial", 11, "bold"), bg="#f8f9fa", fg="#5f6368", padx=15, pady=15)
input_frame.pack(fill="x", padx=20, pady=10)

# Gelir 
tk.Label(input_frame, text="Monthly Income ($):", font=("Arial", 11), bg="#f8f9fa").grid(row=0, column=0, sticky="w", pady=8)
income_entry = ttk.Entry(input_frame, font=("Arial", 11))
income_entry.insert(0, "2000") 
income_entry.grid(row=0, column=1, padx=15, sticky="ew")

# Kredi
tk.Label(input_frame, text="Credit Score (300-850):", font=("Arial", 11), bg="#f8f9fa").grid(row=1, column=0, sticky="w", pady=8)
score_entry = ttk.Entry(input_frame, font=("Arial", 11))
score_entry.insert(0, "500") 
score_entry.grid(row=1, column=1, padx=15, sticky="ew")

# Borç 
tk.Label(input_frame, text="Total Debt ($):", font=("Arial", 11), bg="#f8f9fa").grid(row=2, column=0, sticky="w", pady=8)
debt_entry = ttk.Entry(input_frame, font=("Arial", 11))
debt_entry.insert(0, "3000") 
debt_entry.grid(row=2, column=1, padx=15, sticky="ew")

input_frame.columnconfigure(1, weight=1)

status_label = tk.Label(root, text="Ready to analyze.", font=("Arial", 10, "italic"), bg="#f8f9fa", fg="#5f6368")
status_label.pack(pady=(15, 2))

progress = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate")
progress.pack(pady=5)

run_button = tk.Button(root, text="Run AI Decision", font=("Arial", 12, "bold"), bg="#1a73e8", fg="white", activebackground="#1557b0", activeforeground="white", relief="flat", padx=20, pady=8, command=run_ai_decision)
run_button.pack(pady=15)


result_frame = tk.Frame(root, padx=15, pady=15)

root.mainloop()