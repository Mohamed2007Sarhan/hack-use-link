# 🚀 Flask File Receiver with Cloudflared Tunnel

A modern, sleek graphical user interface (GUI) application for the Flask file receiver with secure Cloudflared tunnel integration.

## 🌟 Features

- **🖥️ Modern Dark Theme GUI** - Sleek black interface with intuitive controls
- **⚡ Server Management** - Start/Stop Flask server with one click
- **🔗 Secure Tunneling** - Create secure HTTPS tunnels with Cloudflared
- **📂 File Serving** - Serve files from any directory (default: Pictures folder)
- **🔢 Custom Port** - Configure custom port for the server (default: 5000)
- **📋 Real-time Logging** - View server and tunnel logs in real-time
- **🌐 Browser Integration** - Open application directly in your browser
- **📋 Link Sharing** - Generate and copy secure external access links
- **🖱️ Smooth Scrolling** - Vertical scrolling for better navigation

## 🎨 GUI Interface

![GUI Preview](https://placehold.co/800x600/000000/4fc3f7?text=Flask+File+Receiver+GUI)

*Modern dark theme with intuitive controls and real-time status indicators*

## 🚀 Quick Start

1. **Double-click** `run_gui.bat` to start the application
2. **Configure** target directory and port (optional)
3. Click **"▶ START SERVER"** to launch the Flask application
4. Click **"🚀 START TUNNEL"** to create a secure Cloudflared tunnel
5. **Copy and share** the generated link for external access
6. Click **"🌐 OPEN IN BROWSER"** to view locally
7. Use **"⏹ STOP SERVER"** and **"⏹ STOP TUNNEL"** to stop services
8. Click **"❌ EXIT"** to close the application

## 🛠️ How It Works

### Flask Server
The GUI wraps the Flask server and provides a user-friendly interface:
- Executes `main.py` with specified port and target directory
- Automatically configures Windows firewall for the selected port
- Serves files from the configured directory

### Cloudflared Tunnel
Secure external access through Cloudflare:
- Creates ad-hoc tunnels without requiring account setup
- Generates secure HTTPS links with `trycloudflare.com` domains
- Provides encrypted access to your local server

## 📋 Requirements

- **Windows OS** (configured for Windows firewall settings)
- **Python 3.x** installed and added to PATH
- **Flask** (installed via requirements.txt)
- **Cloudflared** executable (included)

## 📁 Project Structure

```
link/
├── gui_app.py          # Main GUI application
├── main.py             # Flask server implementation
├── cloudflared.exe     # Cloudflared tunnel executable
├── run_gui.bat         # GUI launcher script
├── README.md           # This documentation
├── templates/
│   ├── index.html      # Flask template
│   └── styles.css      # Styling
└── user_files/         # Directory for received files
```

## ⚙️ Configuration

### Default Settings
- **Target Directory**: `C:\Users\Moham\OneDrive\Pictures`
- **Port**: `5000`
- **External Access**: Cloudflared tunnel with auto-generated link

### Custom Configuration
1. Modify target directory in the GUI before starting the server
2. Change port number in the GUI before starting the server
3. Generated Cloudflared links are automatically copied to clipboard

## 🔧 Troubleshooting

### Common Issues
1. **Server won't start**: Check if port is already in use
2. **Tunnel not generating link**: Ensure cloudflared.exe is in the same directory
3. **Files not accessible**: Verify target directory permissions

### Log Analysis
- **[INFO]**: Normal operations and status updates
- **[OUTPUT]**: Server output and responses
- **[ERROR]**: Error messages and exceptions
- **[CLOUDFLARED]**: Tunnel creation and link generation
- **[DEBUG]**: Detailed debugging information

## 🔒 Security

- **Local Access**: Only accessible from localhost by default
- **External Access**: Secure HTTPS tunnels via Cloudflare
- **No Upload**: Files are served directly from your local machine
- **No Storage**: No third-party storage of your files

## 🆘 Support

For issues or feature requests:
1. Check the log output for error messages
2. Verify all requirements are met
3. Ensure cloudflared.exe is not blocked by antivirus
4. Contact support with detailed error logs

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

*Made with ❤️ for secure file sharing*