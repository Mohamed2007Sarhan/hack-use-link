# Flask File Receiver GUI Application

This is a graphical user interface (GUI) wrapper for the Flask file receiver application.

## Features

- Start/Stop the Flask server with a single click
- Configure the target directory for file serving
- Set custom port for the server
- View server logs in real-time
- Open the application in your default browser

## How to Use

1. Double-click on `run_gui.bat` to start the GUI application
2. (Optional) Change the target directory if you want to serve files from a different location
3. (Optional) Change the port if you want to use a different port (default is 5000)
4. Click "Start Server" to start the Flask application
5. Click "Open in Browser" to open the application in your default browser
6. Click "Stop Server" to stop the Flask application
7. Click "Exit" to close the GUI

## How It Works

The GUI application wraps the Flask server and provides a user-friendly interface to control it. When you click "Start Server", it runs the `main.py` script with the specified port and target directory as command-line arguments.

## Requirements

- Python 3.x
- Flask (installed via requirements.txt)
- Windows OS (currently configured for Windows firewall settings)