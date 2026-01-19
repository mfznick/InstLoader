import tkinter as tk
from tkinter import messagebox
from downloader import InstaDownloader  # Assuming the downloader class is in downloader.py

class InstaGUI:
    def __init__(self, root):
        self.root = root
        root.title("Instagram Post Downloader")

        self.downloader = InstaDownloader()

        # URL Entry
        self.url_label = tk.Label(root, text="Instagram Post URL:")
        self.url_label.pack(pady=5)

        self.url_entry = tk.Entry(root, width=50)
        self.url_entry.pack(pady=5)

        # Download Button
        self.download_btn = tk.Button(root, text="Download & Save JSON", command=self.handle_download)
        self.download_btn.pack(pady=20)

        # Status Label
        self.status_label = tk.Label(root, text="")
        self.status_label.pack(pady=5)

    def handle_download(self):
        url = self.url_entry.get()
        if not url:
            messagebox.showwarning("Error", "Please enter a URL")
            return

        self.download_btn.config(state=tk.DISABLED, text="Downloading...")
        self.root.update()
        
        result = self.downloader.get_post_data(url)
        
        if result is True:
            messagebox.showinfo("Success", "Post and metadata downloaded successfully!")
        else:
            messagebox.showerror("Error", f"Failed to download: {result}")
        
        self.download_btn.config(state=tk.NORMAL, text="Download & Save JSON")

if __name__ == "__main__":
    root = tk.Tk()
    app = InstaGUI(root)
    root.mainloop()