import os
import shutil
import json
from openpyxl import load_workbook
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk

CONFIG_FILE = "config.json"

# ===== GUI =====
root = tk.Tk()
root.title("SCREENSHOTS RENAMER")
root.geometry("700x570")
root.configure(bg="#d9e6f2")
root.eval('tk::PlaceWindow . center')

# ===== Tkinter Variables (after root is created) =====
try:
    with open(CONFIG_FILE, "r") as f:
        config = json.load(f)
        excel_path_var = tk.StringVar(root, value=config.get("excel_path", ""))
except FileNotFoundError:
    excel_path_var = tk.StringVar(root, value="")

folder_path_var = tk.StringVar(root)
start_row_var = tk.StringVar(root)
end_row_var = tk.StringVar(root)

# ===== Function to clean illegal characters =====
def fix_name(name):
    if not name:
        return "", ""
    original = str(name).strip()
    forbidden = ["/", ":"]
    fixed = original
    for sym in forbidden:
        fixed = fixed.replace(sym, "")

    if fixed != original:
        log_text.insert(tk.END, f"🛠️ Fixed name: '{original}' → '{fixed}'\n", "fix")
    return original, fixed

# ===== Function to print end card inside log =====
def print_end_card():
    message = "✨ By Maligireddy Dinesh Reddy ✨"
    width = len(message) + 2
    log_text.insert(tk.END, "\n" + "  " + "*" * width + "\n", "end")
    log_text.insert(tk.END, f"* {message} *\n", "end")
    log_text.insert(tk.END, "  " + "*" * width + "\n", "end")
    log_text.see(tk.END)

# ===== Browse Excel function that saves path permanently =====
def browse_excel():
    path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx")])
    if path:
        excel_path_var.set(path)
        with open(CONFIG_FILE, "w") as f:
            json.dump({"excel_path": path}, f)

# ===== Main script function =====
def run_script():
    excel_file = excel_path_var.get()
    source_folder = folder_path_var.get()
    try:
        start_row = int(start_row_var.get())
        end_row = int(end_row_var.get())
    except ValueError:
        messagebox.showerror("Error", "Start and End rows must be numbers.")
        return

    if not os.path.exists(excel_file):
        messagebox.showerror("Error", "Excel file not found.")
        return
    if not os.path.exists(source_folder):
        messagebox.showerror("Error", "Screenshots folder not found.")
        return

    # Prepare destination folder
    parent_dir = os.path.dirname(source_folder)
    folder_name = os.path.basename(source_folder)
    dest_folder = os.path.join(parent_dir, f"{folder_name}_renamed")
    os.makedirs(dest_folder, exist_ok=True)

    # Load Excel
    wb = load_workbook(excel_file)
    ws = wb.active
    new_names = [ws.cell(row=i, column=1).value for i in range(start_row, end_row + 1)]

    # Get files
    files = [f for f in os.listdir(source_folder) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.dng'))]
    files = sorted(files)

    log_text.delete(1.0, tk.END)

    issues_found = False
    warnings_count = 0
    if len(files) != len(new_names):
        log_text.insert(tk.END, f"⚠️ WARNING: Mismatch detected! Photos: {len(files)}, Names: {len(new_names)}\n", "warn")
        issues_found = True
        warnings_count += 1
    
    skipped = []
    renamed_count = 0

    for i, filename in enumerate(files):
        if i < len(new_names):
            old_path = os.path.join(source_folder, filename)
            original, fixed = fix_name(new_names[i])
            new_name = fixed + os.path.splitext(filename)[1]

            if len(new_name) > 250:
                skipped.append((original, len(new_name)))
                log_text.insert(tk.END, f"⏭️ Skipped ({i+1}/{len(files)}): {filename} (too long)\n", "skip")
                issues_found = True
                continue

            new_path = os.path.join(dest_folder, new_name)
            shutil.copy2(old_path, new_path)
            renamed_count += 1
            log_text.insert(tk.END, f"✅ ({i+1}/{len(files)}) {filename} → {new_name}\n", "ok")

    if skipped:
        log_text.insert(tk.END, "\n⚠️ Some files were skipped (too long >250 chars):\n", "warn")
        for orig, length in skipped:
            log_text.insert(tk.END, f"   {orig[:60]}... ({length} chars)\n", "skip")

    # Summary
    skipped_count = len(skipped)
    summary = f"\n📊 Summary: ✅ {renamed_count} renamed, ⏭️ {skipped_count} skipped, ⚠️ {warnings_count} warnings\n"
    log_text.insert(tk.END, summary, "summary")

    log_text.insert(tk.END, f"\n🎉 Done! Photos renamed and saved in:\n{dest_folder}\n", "done")
    print_end_card()

# ===== GUI Layout =====
frame = tk.Frame(root, bg="#d9e6f2")
frame.pack(expand=True)

# Excel file
tk.Label(frame, text="Excel File:", bg="#d9e6f2").pack(pady=(10, 0))
tk.Entry(frame, textvariable=excel_path_var, width=60, justify="center").pack(pady=2)
tk.Button(frame, text="Browse", command=browse_excel).pack(pady=5)

# Screenshots folder
tk.Label(frame, text="Screenshots Folder:", bg="#d9e6f2").pack(pady=(10, 0))
tk.Entry(frame, textvariable=folder_path_var, width=60, justify="center").pack(pady=2)
tk.Button(frame, text="Browse", command=lambda: folder_path_var.set(filedialog.askdirectory())).pack(pady=5)

# Start and End Rows
tk.Label(frame, text="Start Row:", bg="#d9e6f2").pack(pady=(10, 0))
tk.Entry(frame, textvariable=start_row_var, width=15, justify="center").pack(pady=2)

tk.Label(frame, text="End Row:", bg="#d9e6f2").pack(pady=(10, 0))
tk.Entry(frame, textvariable=end_row_var, width=15, justify="center").pack(pady=2)

# Run button
tk.Button(frame, text="Start Rename", command=run_script,
          bg="white", fg="black", width=20, height=2).pack(pady=20)

# Log area
log_text = scrolledtext.ScrolledText(root, width=250, height=25, bg="black", fg="white", font=("Courier", 14))
log_text.pack(padx=10, pady=10)

# Log colors
log_text.tag_config("ok", foreground="lightgreen")
log_text.tag_config("fix", foreground="yellow")
log_text.tag_config("warn", foreground="red")
log_text.tag_config("skip", foreground="orange")
log_text.tag_config("done", foreground="cyan")
log_text.tag_config("summary", foreground="violet")
log_text.tag_config("end", foreground="white")

root.mainloop()