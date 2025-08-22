import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import subprocess
import os
import sys
print("Using Python from:", sys.executable)

sys.path.insert(0, "D:/SecureVoiceMessenger/.venv/Lib/site-packages")


# --- Helper Functions ---
def run_script(script_name):
    try:
        subprocess.run(["python", script_name], check=True)
        log_message(f"{script_name} executed successfully.\n")
    except subprocess.CalledProcessError as e:
        log_message(f"Error running {script_name}:\n{e}\n")
    except Exception as e:
        log_message(f"Unexpected error:\n{e}\n")

def select_file():
    file_path = filedialog.askopenfilename(title="Select File", filetypes=[("WAV files", "*.wav"), ("All files", "*.*")])
    if file_path:
        log_message(f"Selected file: {file_path}")
    return file_path

def log_message(msg):
    log_area.configure(state='normal')
    log_area.insert(tk.END, msg + "\n")
    log_area.configure(state='disabled')
    log_area.see(tk.END)

# --- GUI Window ---
root = tk.Tk()
root.title("Secure Voice Messenger")
root.geometry("600x500")
root.resizable(False, False)

style = ttk.Style()
style.configure("TButton", padding=6, relief="flat", font=("Arial", 12))
style.configure("TNotebook.Tab", font=("Arial", 11))

# --- Tabs ---
tabs = ttk.Notebook(root)
tab1 = ttk.Frame(tabs)
tab2 = ttk.Frame(tabs)
tab3 = ttk.Frame(tabs)
tab4 = ttk.Frame(tabs)
tabs.add(tab1, text='🎙️ Record')
tabs.add(tab2, text='🔐 Encrypt')
tabs.add(tab3, text='🔓 Decrypt')
tabs.add(tab4, text='🔊 Play')
tabs.pack(expand=1, fill='both')

# --- Tab 1: Record ---
ttk.Label(tab1, text="Record your voice message", font=("Arial", 14)).pack(pady=20)
ttk.Button(tab1, text="Start Recording", command=lambda: run_script("record.py")).pack(pady=10)

# --- Tab 2: Encrypt ---
ttk.Label(tab2, text="Encrypt your recorded message", font=("Arial", 14)).pack(pady=20)
ttk.Button(tab2, text="Encrypt", command=lambda: run_script("encrypt.py")).pack(pady=10)

# --- Tab 3: Decrypt ---
ttk.Label(tab3, text="Decrypt the encrypted message", font=("Arial", 14)).pack(pady=20)
ttk.Button(tab3, text="Decrypt", command=lambda: run_script("decrypt.py")).pack(pady=10)

# --- Tab 4: Play ---
ttk.Label(tab4, text="Play the decrypted audio", font=("Arial", 14)).pack(pady=20)
ttk.Button(tab4, text="Play Audio", command=lambda: run_script("play.py")).pack(pady=10)

# --- Log Area ---
log_area = scrolledtext.ScrolledText(root, height=10, font=("Courier", 10))
log_area.pack(fill="both", padx=10, pady=10)
log_area.configure(state='disabled')

# --- Run GUI ---
root.mainloop()
