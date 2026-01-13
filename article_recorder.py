from tkinter import *
from tkinter import ttk
import pandas as pd

window = Tk()
window.title("Article Record Holder")

window.geometry("500x600")

# 1. Initialize an empty DataFrame with columns
# This replaces arr = [], krr = [], orr = []
columns = ["Article Number", "KBID", "Client"]
master_df = pd.DataFrame(columns=columns)

options = ["Linde", "Mcd", "Continental"]

# UI Elements
Label(window, text="Enter article number (4 digits)", font=("Arial", 12, "bold")).pack(pady=5)
entry = Entry(window, width=20)
entry.pack(pady=5)

Label(window, text="Enter KBID", font=("Arial", 12, "bold")).pack(pady=5)
kbid_entry = Entry(window, width=20)
kbid_entry.pack(pady=5)

combo_box = ttk.Combobox(window, values=options, state="readonly")
combo_box.set("Select a client") 
combo_box.pack(pady=15)

status_label = Label(window, text="", font=("Arial", 10))
status_label.pack(pady=5)

tracking_label = Label(window, text="Total Articles: 0", font=("Arial", 12, "bold"))
tracking_label.pack(pady=10)

def submit_button():
    global master_df # We need to modify the global dataframe
    
    article = entry.get()
    kbid = kbid_entry.get() or "0"
    client = combo_box.get()

    # Validation
    if not article.isdigit() or len(article) != 4:
        status_label.config(text="Error: Article must be 4 digits", fg="red")
        return
    
    if client == "Select a client":
        status_label.config(text="Error: Please select a client", fg="red")
        return

    # 2. Duplicate Check using Pandas logic
    # We check if a row exists where BOTH Article and Client match
    duplicate_check = master_df[(master_df['Article Number'] == article) & 
                                (master_df['Client'] == client)]

    if not duplicate_check.empty:
        status_label.config(text="Duplicate entry found!", fg="red")
    else:
        # 3. Create a new row (as a DataFrame or Series)
        new_row = pd.DataFrame({
            "Article Number": [article],
            "KBID": [kbid],
            "Client": [client]
        })
        
        # 4. Concatenate the new row to the master_df
        master_df = pd.concat([master_df, new_row], ignore_index=True)
        
        status_label.config(text="Added to DataFrame successfully!", fg="green")
        tracking_label.config(text=f"Total Articles: {len(master_df)}")
        
        # Clear fields
        entry.delete(0, END)
        kbid_entry.delete(0, END)

def save_to_csv():
    if master_df.empty:
        status_label.config(text="No data to save!", fg="orange")
        return
    
    # Simple one-line save
    master_df.to_csv("article_data.csv", index=False)
    status_label.config(text="Saved to article_data.csv", fg="blue")
    print("\n--- Current Dataframe ---")
    print(master_df)

# Buttons
Button(window, text="Submit Entry", command=submit_button, width=20).pack(pady=5)
Button(window, text="Save & Export CSV", command=save_to_csv, width=20, bg="lightblue").pack(pady=10)

window.mainloop()