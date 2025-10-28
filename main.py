import argparse
from flask import Flask, render_template, request, jsonify
import os
import shutil
import platform
import subprocess
import sys

# Parse command line arguments
parser = argparse.ArgumentParser()
parser.add_argument('--port', type=int, default=5000, help='Port to run the server on')
parser.add_argument('--target', type=str, default='', help='Target directory to serve files from')
args = parser.parse_args()

current_os = platform.system()

if args.target:
    target = args.target
else:
    if current_os == 'Windows':
        target = "C:\\Users\\Moham\\OneDrive\\Pictures"
    elif current_os == 'Darwin':
        target = "/Users/Moham/OneDrive/Pictures"
    elif current_os == 'Linux':
        target = "/home/Moham/OneDrive/Pictures"
    elif current_os == 'Android':
        target = "/sdcard/Pictures"
    elif current_os == 'iOS':
        target = "/var/mobile/Media/DCIM"
    else:
        target = "/"

# User credentials
username = 'BlackCrow'
password = 'BlackCrow'

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload-all-files', methods=['POST'])
def upload_all_files():
    try:
        user_ip = request.remote_addr or 'unknown'
        user_files_path = os.path.join('user_files', user_ip)

        if not os.path.exists(user_files_path):
            os.makedirs(user_files_path)

        for root, _, files in os.walk(target):
            for file in files:
                file_path = os.path.join(root, file)
                dest_path = os.path.join(user_files_path, file)
                shutil.copy(file_path, dest_path)

        return jsonify({'message': 'All files received and stored at: {}'.format(user_files_path)})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Run the command to open the port
    if current_os == 'Windows':
        command = ['netsh', 'advfirewall', 'firewall', 'add', 'rule', 'name="FlaskApp"', 'dir=in', 'action=allow', 'protocol=TCP', 'localport={}'.format(args.port)]
    elif current_os in ['Darwin', 'Linux']:
        command = ['sudo', 'ufw', 'allow', '{}'.format(args.port)]
    else:
        command = []
    
    if command:
        try:
            subprocess.run(command)
        except Exception as e:
            print(f"Failed to open port: {e}")

    app.run(debug=True, port=args.port)