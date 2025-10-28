import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import subprocess
import threading
import os
import sys
import json
import re

class FlaskAppGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Flask File Receiver App")
        self.root.geometry("950x850")
        self.root.resizable(True, True)
        self.root.configure(bg='#000000')
        
        # Create gradient background effect
        self.create_gradient_background()
        
        # Configure styles for dark theme
        self.setup_styles()
        
        # Variables
        self.flask_process = None
        self.cloudflared_process = None
        self.is_running = False
        self.is_cloudflared_running = False
        
        # Create UI
        self.create_widgets()
        
    def create_gradient_background(self):
        """Create a subtle gradient background effect"""
        self.gradient_frame = tk.Frame(self.root, bg='#000000')
        self.gradient_frame.place(x=0, y=0, relwidth=1, relheight=1)
        
        # Create gradient effect using multiple frames with different shades
        for i in range(20):
            alpha = int(255 * (1 - i/20))
            color = f'#{alpha:02x}{alpha:02x}{alpha:02x}'
            frame = tk.Frame(self.gradient_frame, bg=color, height=2)
            frame.pack(fill='x')
        
    def setup_styles(self):
        """Configure custom styles for the dark-themed GUI"""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure frame styles with gradient-like effects
        self.style.configure('Dark.TFrame', background='#0a0a0a')
        self.style.configure('ButtonFrame.TFrame', background='#121212')
        self.style.configure('Section.TFrame', background='#1a1a1a')
        self.style.configure('Header.TFrame', background='#0f0f0f')
        
        # Configure button styles with modern flat design
        self.style.configure('Start.TButton', 
                           foreground='#ffffff', 
                           background='#00c853',
                           font=('Helvetica', 11, 'bold'),
                           padding=12,
                           relief='flat',
                           borderwidth=0,
                           focuscolor='#00c853')
        
        self.style.map('Start.TButton', 
                      background=[('active', '#00e676'), ('pressed', '#009624')])
        
        self.style.configure('Stop.TButton', 
                           foreground='#ffffff', 
                           background='#ff5252',
                           font=('Helvetica', 11, 'bold'),
                           padding=12,
                           relief='flat',
                           borderwidth=0)
        
        self.style.map('Stop.TButton', 
                      background=[('active', '#ff8a80'), ('pressed', '#d32f2f')])
        
        self.style.configure('Browser.TButton', 
                           foreground='#ffffff', 
                           background='#2979ff',
                           font=('Helvetica', 11, 'bold'),
                           padding=12,
                           relief='flat',
                           borderwidth=0)
        
        self.style.map('Browser.TButton', 
                      background=[('active', '#448aff'), ('pressed', '#2962ff')])
        
        self.style.configure('Cloudflared.TButton', 
                           foreground='#ffffff', 
                           background='#9c27b0',
                           font=('Helvetica', 11, 'bold'),
                           padding=12,
                           relief='flat',
                           borderwidth=0)
        
        self.style.map('Cloudflared.TButton', 
                      background=[('active', '#ba68c8'), ('pressed', '#7b1fa2')])
        
        self.style.configure('Copy.TButton', 
                           foreground='#ffffff', 
                           background='#ff6d00',
                           font=('Helvetica', 11, 'bold'),
                           padding=12,
                           relief='flat',
                           borderwidth=0)
        
        self.style.map('Copy.TButton', 
                      background=[('active', '#ff9e40'), ('pressed', '#e65100')])
        
        self.style.configure('Exit.TButton', 
                           foreground='#ffffff', 
                           background='#757575',
                           font=('Helvetica', 11, 'bold'),
                           padding=12,
                           relief='flat',
                           borderwidth=0)
        
        self.style.map('Exit.TButton', 
                      background=[('active', '#9e9e9e'), ('pressed', '#616161')])
        
        # Configure label styles with modern typography
        self.style.configure('Title.TLabel', 
                           font=('Helvetica', 24, 'bold'),
                           foreground='#ffffff',
                           background='#0a0a0a',
                           padding=20)
        
        self.style.configure('SectionHeader.TLabel', 
                           font=('Helvetica', 16, 'bold'),
                           foreground='#4fc3f7',
                           background='#0a0a0a',
                           padding=15)
        
        self.style.configure('SubHeader.TLabel', 
                           font=('Helvetica', 12, 'bold'),
                           foreground='#bdbdbd',
                           background='#0a0a0a',
                           padding=10)
        
        self.style.configure('Status.TLabel', 
                           font=('Helvetica', 13, 'bold'),
                           padding=12,
                           background='#0a0a0a')
        
        # Configure entry styles with modern look
        self.style.configure('Dark.TEntry',
                           fieldbackground='#2a2a2a',
                           foreground='#ffffff',
                           insertcolor='#ffffff',
                           font=('Helvetica', 11),
                           borderwidth=2,
                           relief='flat')
        
    def create_widgets(self):
        # Create a canvas and scrollbar for vertical scrolling
        canvas = tk.Canvas(self.root, bg='#000000', highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas, style='Dark.TFrame')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Bind mousewheel to canvas for scrolling
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
            
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # Main frame with dark theme inside scrollable frame
        main_frame = ttk.Frame(scrollable_frame, style='Dark.TFrame', padding="35")
        main_frame.grid(row=0, column=0, sticky="nesw")
        
        # Configure grid weights
        scrollable_frame.columnconfigure(0, weight=1)
        scrollable_frame.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(8, weight=1)
        
        # Title with enhanced styling
        title_frame = ttk.Frame(main_frame, style='Header.TFrame')
        title_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 25))
        
        title_label = ttk.Label(title_frame, text="FLASK FILE RECEIVER", style='Title.TLabel')
        title_label.pack(pady=10)
        
        # Header separator with gradient effect
        separator = tk.Frame(main_frame, height=4, bg='#424242')
        separator.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 30))
        
        # === SERVER CONFIGURATION SECTION ===
        config_frame = ttk.Frame(main_frame, style='Section.TFrame', padding="20")
        config_frame.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(0, 25))
        config_frame.columnconfigure(1, weight=1)
        
        ttk.Label(config_frame, text="⚙️ SERVER CONFIGURATION", style='SectionHeader.TLabel').grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 20))
        
        # Target directory
        ttk.Label(config_frame, text="📂 Target Directory:", style='SubHeader.TLabel').grid(row=1, column=0, sticky="w", pady=10)
        self.target_dir_var = tk.StringVar(value="C:\\Users\\Moham\\OneDrive\\Pictures")
        target_dir_entry = ttk.Entry(config_frame, textvariable=self.target_dir_var, width=75, style='Dark.TEntry')
        target_dir_entry.grid(row=1, column=1, sticky="ew", pady=10, padx=(20, 0), ipady=8)
        
        # Port
        ttk.Label(config_frame, text="🔌 Port:", style='SubHeader.TLabel').grid(row=2, column=0, sticky="w", pady=10)
        self.port_var = tk.StringVar(value="5000")
        port_entry = ttk.Entry(config_frame, textvariable=self.port_var, width=15, style='Dark.TEntry')
        port_entry.grid(row=2, column=1, sticky="w", pady=10, padx=(20, 0), ipady=8)
        
        # === SERVER CONTROL BUTTONS ===
        server_button_frame = ttk.Frame(main_frame, style='ButtonFrame.TFrame', padding="20")
        server_button_frame.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(0, 25))
        
        self.start_button = ttk.Button(server_button_frame, text="▶ START SERVER", style='Start.TButton', command=self.start_server)
        self.start_button.pack(side=tk.LEFT, padx=(0, 20))
        
        self.stop_button = ttk.Button(server_button_frame, text="⏹ STOP SERVER", style='Stop.TButton', command=self.stop_server, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=(0, 20))
        
        self.open_browser_button = ttk.Button(server_button_frame, text="🌐 OPEN IN BROWSER", style='Browser.TButton', command=self.open_browser, state=tk.DISABLED)
        self.open_browser_button.pack(side=tk.LEFT, padx=(0, 20))
        
        # === CLOUDFLARED SECTION ===
        cloudflared_frame = ttk.Frame(main_frame, style='Section.TFrame', padding="20")
        cloudflared_frame.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(0, 25))
        cloudflared_frame.columnconfigure(1, weight=1)
        
        ttk.Label(cloudflared_frame, text="🔗 CLOUDFLARED TUNNEL", style='SectionHeader.TLabel').grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 20))
        
        # Cloudflared link display
        ttk.Label(cloudflared_frame, text="🔗 Generated Link:", style='SubHeader.TLabel').grid(row=1, column=0, sticky="w", pady=10)
        self.link_var = tk.StringVar(value="Not generated yet")
        self.link_entry = ttk.Entry(cloudflared_frame, textvariable=self.link_var, width=75, style='Dark.TEntry', state='readonly')
        self.link_entry.grid(row=1, column=1, sticky="ew", pady=10, padx=(20, 0), ipady=8)
        
        # Cloudflared control buttons
        cloudflared_button_frame = ttk.Frame(cloudflared_frame, style='ButtonFrame.TFrame', padding="10")
        cloudflared_button_frame.grid(row=2, column=0, columnspan=2, sticky="w", pady=(20, 0))
        
        self.cloudflared_button = ttk.Button(cloudflared_button_frame, text="🚀 START TUNNEL", style='Cloudflared.TButton', command=self.start_cloudflared, state=tk.DISABLED)
        self.cloudflared_button.pack(side=tk.LEFT, padx=(0, 20))
        
        self.copy_button = ttk.Button(cloudflared_button_frame, text="📋 COPY LINK", style='Copy.TButton', command=self.copy_link, state=tk.DISABLED)
        self.copy_button.pack(side=tk.LEFT, padx=(0, 20))
        
        # === STATUS INDICATOR ===
        status_frame = ttk.Frame(main_frame, style='Section.TFrame', padding="20")
        status_frame.grid(row=5, column=0, columnspan=2, sticky="ew", pady=(0, 25))
        
        ttk.Label(status_frame, text="📊 STATUS", style='SectionHeader.TLabel').grid(row=0, column=0, sticky="w", pady=(0, 15))
        
        self.status_var = tk.StringVar(value="● SERVER STOPPED | ● CLOUDFLARED INACTIVE")
        self.status_label = ttk.Label(status_frame, textvariable=self.status_var, style='Status.TLabel', foreground="#ff5252")
        self.status_label.grid(row=1, column=0, sticky="w")
        
        # === LOG SECTION ===
        log_frame = ttk.Frame(main_frame, style='Section.TFrame', padding="20")
        log_frame.grid(row=6, column=0, columnspan=2, sticky="nesw", pady=(0, 25))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(2, weight=1)
        
        ttk.Label(log_frame, text="📝 SERVER LOG", style='SectionHeader.TLabel').grid(row=0, column=0, sticky="w", pady=(0, 15))
        
        log_controls_frame = ttk.Frame(log_frame, style='ButtonFrame.TFrame')
        log_controls_frame.grid(row=1, column=0, sticky="w", pady=(0, 15))
        
        clear_log_button = ttk.Button(log_controls_frame, text="🗑️ CLEAR LOG", style='Exit.TButton', command=self.clear_log)
        clear_log_button.pack(side=tk.LEFT)
        
        # Create a frame for the log text with border
        log_text_container = tk.Frame(log_frame, bg='#424242', relief='flat', bd=1)
        log_text_container.grid(row=2, column=0, sticky="nesw")
        log_text_container.columnconfigure(0, weight=1)
        log_text_container.rowconfigure(0, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(
            log_text_container, 
            height=18, 
            font=('Consolas', 11),
            bg='#1a1a1a',
            fg='#e0e0e0',
            insertbackground='#ffffff',
            selectbackground='#424242',
            relief='flat',
            bd=3
        )
        self.log_text.grid(row=0, column=0, sticky="nesw")
        
        # === EXIT BUTTON ===
        exit_button_frame = ttk.Frame(main_frame, style='Dark.TFrame', padding="10")
        exit_button_frame.grid(row=7, column=0, columnspan=2, pady=(0, 20))
        
        exit_button = ttk.Button(exit_button_frame, text="❌ EXIT APPLICATION", style='Exit.TButton', command=self.exit_app)
        exit_button.pack()
        
    def clear_log(self):
        """Clear the log text area"""
        self.log_text.delete(1.0, tk.END)
        
    def start_server(self):
        if not self.is_running:
            self.is_running = True
            self.update_status()
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
            self.cloudflared_button.config(state=tk.NORMAL)
            
            # Add starting message to log
            self.log_text.insert(tk.END, "[INFO] Starting Flask server...\n")
            self.log_text.see(tk.END)
            
            # Start Flask app in a separate thread
            thread = threading.Thread(target=self.run_flask_app)
            thread.daemon = True
            thread.start()
            
    def run_flask_app(self):
        try:
            # Get port and target directory from GUI
            port = self.port_var.get()
            target_dir = self.target_dir_var.get()
            
            # Run the Flask app with arguments
            cmd = [
                sys.executable, 
                os.path.join(os.path.dirname(__file__), "main.py"),
                "--port", port
            ]
            
            if target_dir:
                cmd.extend(["--target", target_dir])
                
            self.flask_process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE, 
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            # Update UI
            self.root.after(0, lambda: self.log_text.insert(tk.END, f"[INFO] Server started on port {port}\n"))
            self.root.after(0, lambda: self.log_text.see(tk.END))
            self.root.after(0, self.update_status)
            
            # Capture output in a separate thread
            output_thread = threading.Thread(target=self.capture_output)
            output_thread.daemon = True
            output_thread.start()
                    
        except Exception as e:
            self.root.after(0, lambda: self.log_text.insert(tk.END, f"[ERROR] {str(e)}\n"))
            self.root.after(0, self.update_status)
            self.root.after(0, lambda: self.start_button.config(state=tk.NORMAL))
            self.root.after(0, lambda: self.stop_button.config(state=tk.DISABLED))
            self.root.after(0, lambda: self.cloudflared_button.config(state=tk.DISABLED))
            self.is_running = False
            
    def capture_output(self):
        """Capture output from the Flask process"""
        try:
            if self.flask_process:
                # Read stdout
                while self.flask_process.poll() is None and self.is_running:
                    if self.flask_process.stdout:
                        output = self.flask_process.stdout.readline()
                        if output:
                            self.root.after(0, lambda l=output: self.log_text.insert(tk.END, f"[OUTPUT] {l}"))
                            self.root.after(0, lambda: self.log_text.see(tk.END))
                        
                # Read any remaining output
                if self.flask_process.stdout:
                    for line in self.flask_process.stdout:
                        self.root.after(0, lambda l=line: self.log_text.insert(tk.END, f"[OUTPUT] {l}"))
                        self.root.after(0, lambda: self.log_text.see(tk.END))
                        
                # Read stderr
                if self.flask_process.stderr:
                    for line in self.flask_process.stderr:
                        self.root.after(0, lambda l=line: self.log_text.insert(tk.END, f"[ERROR] {l}"))
                        self.root.after(0, lambda: self.log_text.see(tk.END))
        except Exception as e:
            self.root.after(0, lambda: self.log_text.insert(tk.END, f"[ERROR] Output capture failed: {str(e)}\n"))
            
    def start_cloudflared(self):
        if not self.is_cloudflared_running and self.is_running:
            self.is_cloudflared_running = True
            self.update_status()
            self.cloudflared_button.config(text="⏹ STOP TUNNEL")
            
            # Add starting message to log
            self.log_text.insert(tk.END, "[INFO] Starting Cloudflared tunnel...\n")
            self.log_text.see(tk.END)
            
            # Start Cloudflared in a separate thread
            thread = threading.Thread(target=self.run_cloudflared)
            thread.daemon = True
            thread.start()
    
    def run_cloudflared(self):
        try:
            port = self.port_var.get()
            # Run cloudflared to create a tunnel with proper command structure
            cloudflared_path = os.path.join(os.path.dirname(__file__), "cloudflared.exe")
            
            # Use the simpler tunnel command that creates an ad-hoc tunnel
            cmd = f'"{cloudflared_path}" tunnel --url http://localhost:{port}'
            self.root.after(0, lambda: self.log_text.insert(tk.END, f"[DEBUG] Executing command: {cmd}\n"))
            self.root.after(0, lambda: self.log_text.see(tk.END))
            
            # Use shell=True to ensure proper execution
            self.cloudflared_process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE, 
                text=True,
                bufsize=1,
                universal_newlines=True,
                shell=True
            )
            
            # Capture Cloudflared output to extract the link
            self.capture_cloudflared_output()
                    
        except Exception as e:
            self.root.after(0, lambda: self.log_text.insert(tk.END, f"[ERROR] Failed to start Cloudflared: {str(e)}\n"))
            self.root.after(0, self.update_status)
            self.is_cloudflared_running = False
            
    def capture_cloudflared_output(self):
        """Capture output from the Cloudflared process to extract the link"""
        try:
            if self.cloudflared_process:
                # Read stdout to find the link
                while self.cloudflared_process.poll() is None and self.is_cloudflared_running:
                    if self.cloudflared_process.stdout:
                        output = self.cloudflared_process.stdout.readline()
                        if output:
                            self.root.after(0, lambda l=output: self.log_text.insert(tk.END, f"[CLOUDFLARED] {l}"))
                            self.root.after(0, lambda: self.log_text.see(tk.END))
                            
                            # Extract the link if found - improved detection for Cloudflared tunnel output
                            # Look for the specific pattern in Cloudflared tunnel output
                            if "trycloudflare.com" in output or ".cloudflare" in output:
                                import re
                                # More specific pattern for Cloudflared tunnel URLs
                                url_patterns = [
                                    r'https://[a-zA-Z0-9\-]+\.trycloudflare\.com',
                                    r'https://[a-zA-Z0-9\-]+\.cloudflare\.com',
                                    r'https://[a-zA-Z0-9\-]+\.cfargotunnel\.com'
                                ]
                                
                                for pattern in url_patterns:
                                    url_matches = re.findall(pattern, output)
                                    for url in url_matches:
                                        # Validate it's a proper Cloudflared tunnel URL
                                        if any(domain in url for domain in [".trycloudflare.com", ".cloudflare.com", ".cfargotunnel.com"]):
                                            self.root.after(0, lambda u=url: self.link_var.set(u))
                                            self.root.after(0, lambda: self.copy_button.config(state=tk.NORMAL))
                                            self.root.after(0, lambda u=url: self.log_text.insert(tk.END, f"[INFO] Cloudflared tunnel link: {u}\n"))
                                            self.root.after(0, lambda: self.log_text.see(tk.END))
                                            return  # Exit after finding the first valid link
                        
                # Read any remaining output after process ends
                if self.cloudflared_process.stdout:
                    for line in self.cloudflared_process.stdout:
                        self.root.after(0, lambda l=line: self.log_text.insert(tk.END, f"[CLOUDFLARED] {l}"))
                        self.root.after(0, lambda: self.log_text.see(tk.END))
                        
                        # Check remaining output for links as well
                        if "trycloudflare.com" in line or ".cloudflare" in line:
                            import re
                            url_patterns = [
                                r'https://[a-zA-Z0-9\-]+\.trycloudflare\.com',
                                r'https://[a-zA-Z0-9\-]+\.cloudflare\.com',
                                r'https://[a-zA-Z0-9\-]+\.cfargotunnel\.com'
                            ]
                            
                            for pattern in url_patterns:
                                url_matches = re.findall(pattern, line)
                                for url in url_matches:
                                    if any(domain in url for domain in [".trycloudflare.com", ".cloudflare.com", ".cfargotunnel.com"]):
                                        self.root.after(0, lambda u=url: self.link_var.set(u))
                                        self.root.after(0, lambda: self.copy_button.config(state=tk.NORMAL))
                                        self.root.after(0, lambda u=url: self.log_text.insert(tk.END, f"[INFO] Cloudflared tunnel link: {u}\n"))
                                        self.root.after(0, lambda: self.log_text.see(tk.END))
                                        return
                        
                # Read stderr for debugging
                if self.cloudflared_process.stderr:
                    for line in self.cloudflared_process.stderr:
                        self.root.after(0, lambda l=line: self.log_text.insert(tk.END, f"[CLOUDFLARED ERROR] {l}"))
                        self.root.after(0, lambda: self.log_text.see(tk.END))
                        
        except Exception as e:
            self.root.after(0, lambda: self.log_text.insert(tk.END, f"[ERROR] Cloudflared output capture failed: {str(e)}\n"))
            self.root.after(0, lambda: self.log_text.see(tk.END))
            
    def stop_cloudflared(self):
        if self.is_cloudflared_running and self.cloudflared_process:
            self.cloudflared_process.terminate()
            self.cloudflared_process.wait()
            
        self.is_cloudflared_running = False
        self.link_var.set("Not generated yet")
        self.copy_button.config(state=tk.DISABLED)
        self.cloudflared_button.config(text="🚀 START TUNNEL")
        self.log_text.insert(tk.END, "[INFO] Cloudflared tunnel stopped\n")
        self.log_text.see(tk.END)
        self.update_status()
        
    def copy_link(self):
        """Copy the Cloudflared link to clipboard"""
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.link_var.get())
            self.root.update()  # Required for clipboard to work
            self.log_text.insert(tk.END, "[INFO] Link copied to clipboard\n")
            self.log_text.see(tk.END)
        except Exception as e:
            self.log_text.insert(tk.END, f"[ERROR] Failed to copy link: {str(e)}\n")
            self.log_text.see(tk.END)
            
    def stop_server(self):
        if self.is_cloudflared_running:
            self.stop_cloudflared()
            
        if self.is_running and self.flask_process:
            self.flask_process.terminate()
            self.flask_process.wait()
            
        self.is_running = False
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.open_browser_button.config(state=tk.DISABLED)
        self.cloudflared_button.config(state=tk.DISABLED)
        self.log_text.insert(tk.END, "[INFO] Server stopped\n")
        self.log_text.see(tk.END)
        self.update_status()
        
    def open_browser(self):
        import webbrowser
        port = self.port_var.get()
        webbrowser.open(f"http://localhost:{port}")
        self.log_text.insert(tk.END, f"[INFO] Opening browser at http://localhost:{port}\n")
        self.log_text.see(tk.END)
        
    def update_status(self):
        """Update the status label based on server and cloudflared states"""
        server_status = "● SERVER RUNNING" if self.is_running else "● SERVER STOPPED"
        server_color = "#00c853" if self.is_running else "#ff5252"
        
        cloudflared_status = "● CLOUDFLARED ACTIVE" if self.is_cloudflared_running else "● CLOUDFLARED INACTIVE"
        cloudflared_color = "#9c27b0" if self.is_cloudflared_running else "#ff5252"
        
        self.status_var.set(f"{server_status} | {cloudflared_status}")
        self.status_label.config(foreground=server_color if self.is_running else cloudflared_color if self.is_cloudflared_running else "#ff5252")
        
        # Enable/disable buttons based on state
        if self.is_running:
            self.open_browser_button.config(state=tk.NORMAL)
            self.cloudflared_button.config(state=tk.NORMAL)
        else:
            self.open_browser_button.config(state=tk.DISABLED)
            self.cloudflared_button.config(state=tk.DISABLED)
            
        if self.is_cloudflared_running:
            self.cloudflared_button.config(text="⏹ STOP TUNNEL")
        else:
            self.cloudflared_button.config(text="🚀 START TUNNEL")
        
    def exit_app(self):
        if self.is_running:
            self.stop_server()
        self.root.quit()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = FlaskAppGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.exit_app)
    root.mainloop()