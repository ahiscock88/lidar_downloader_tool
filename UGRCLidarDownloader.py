import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
import csv
import os
import urllib.request
import threading


class LidarDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("UGRC Storage File Downloader")
        self.root.geometry("540x280")

        # --- UI Elements ---

        # Base URL Selection
        tk.Label(root, text="Storage Base URL:").grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.url_var = tk.StringVar()
        self.url_var.set("https://storage.googleapis.com/state-of-utah-sgid-downloads/lidar/west-east-utah-2022/QL1/DEMs/")
        tk.Entry(root, textvariable=self.url_var, width=42).grid(row=0, column=1, padx=5, pady=10, columnspan=2, sticky="w")

        # CSV Selection
        tk.Label(root, text="Input CSV File:").grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.csv_path_var = tk.StringVar()
        tk.Entry(root, textvariable=self.csv_path_var, width=32).grid(row=1, column=1, padx=5, pady=10, sticky="w")
        tk.Button(root, text="Browse...", command=self.browse_csv).grid(row=1, column=2, padx=5, pady=10)

        # Save Directory Selection
        tk.Label(root, text="Local Storage Folder:").grid(row=2, column=0, padx=10, pady=10, sticky="e")
        self.save_dir_var = tk.StringVar()
        tk.Entry(root, textvariable=self.save_dir_var, width=32).grid(row=2, column=1, padx=5, pady=10, sticky="w")
        tk.Button(root, text="Browse...", command=self.browse_dir).grid(row=2, column=2, padx=5, pady=10)

        # Progress and Status
        self.progress = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate")
        self.progress.grid(row=3, column=0, columnspan=3, pady=15)

        self.status_var = tk.StringVar()
        self.status_var.set("Ready to download.")
        tk.Label(root, textvariable=self.status_var).grid(row=4, column=0, columnspan=3)

        # Download Button
        self.download_btn = tk.Button(
            root,
            text="Start Download",
            command=self.start_download,
            bg="#2e8b57",
            fg="white",
            font=("Arial", 10, "bold"),
        )
        self.download_btn.grid(row=5, column=0, columnspan=3, pady=10)

    def browse_csv(self):
        filename = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")])
        if filename:
            self.csv_path_var.set(filename)

    def browse_dir(self):
        directory = filedialog.askdirectory()
        if directory:
            self.save_dir_var.set(directory)

    def start_download(self):
        base_url = self.url_var.get().strip()
        csv_file = self.csv_path_var.get()
        save_dir = self.save_dir_var.get()

        # Validations
        if not base_url:
            messagebox.showerror("Error", "Please enter a valid Storage Base URL.")
            return
        if not csv_file or not os.path.exists(csv_file):
            messagebox.showerror("Error", "Please select a valid CSV file.")
            return
        if not save_dir or not os.path.exists(save_dir):
            messagebox.showerror("Error", "Please select a valid local storage folder.")
            return

        # Ensure the URL ends with a trailing slash so paths combine correctly
        if not base_url.endswith('/'):
            base_url += '/'

        self.download_btn.config(state="disabled")
        self.progress['value'] = 0

        # Run in a separate thread so the GUI doesn't freeze
        threading.Thread(target=self.download_files, args=(base_url, csv_file, save_dir), daemon=True).start()

    def download_files(self, base_url, csv_file, save_dir):
        filenames = []
        try:
            with open(csv_file, newline='', encoding='utf-8') as f:
                reader = csv.reader(f)
                for row in reader:
                    if row:  # Skip empty rows
                        file_name = row[0].strip()  # Get the first column
                        if file_name:
                            filenames.append(file_name)
        except Exception as e:
            self.root.after(0, self.update_status, f"Error reading CSV: {e}")
            self.root.after(0, self.reset_button)
            return

        total_files = len(filenames)
        if total_files == 0:
            self.root.after(0, self.update_status, "No filenames found in the first column of the CSV.")
            self.root.after(0, self.reset_button)
            return

        self.root.after(0, self.progress.configure, {'maximum': total_files})

        successful = 0
        failed = 0

        for i, filename in enumerate(filenames):
            self.root.after(0, self.update_status, f"Downloading ({i+1}/{total_files}): {filename}")

            url = base_url + filename
            save_path = os.path.join(save_dir, filename)

            try:
                urllib.request.urlretrieve(url, save_path)
                successful += 1
            except Exception as e:
                print(f"Failed to download {filename} from {url}: {e}")
                failed += 1

            self.root.after(0, self.update_progress, i + 1)

        final_msg = f"Done! Downloaded: {successful} | Failed: {failed}"
        self.root.after(0, self.update_status, final_msg)
        self.root.after(0, self.reset_button)

        if failed > 0:
            self.root.after(
                0,
                lambda: messagebox.showwarning(
                    "Finished with Errors",
                    f"{failed} files failed to download. Check the console for details.",
                ),
            )
        else:
            self.root.after(0, lambda: messagebox.showinfo("Success", "All files downloaded successfully!"))

    def update_progress(self, value):
        self.progress['value'] = value

    def update_status(self, text):
        self.status_var.set(text)

    def reset_button(self):
        self.download_btn.config(state="normal")


if __name__ == "__main__":
    root = tk.Tk()
    app = LidarDownloader(root)
    root.mainloop()
