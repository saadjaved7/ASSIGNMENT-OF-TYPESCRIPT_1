# 🚀 COMPLETE SETUP GUIDE - Step by Step

## ⚡ QUICK START (For Non-Technical Users)

### Step 1: Install Python (If not installed)

**Windows:**
1. Download Python from https://www.python.org/downloads/
2. Run installer and CHECK "Add Python to PATH"
3. Click "Install Now"

**Linux/Mac:**
Python is usually pre-installed. Open terminal and type:
```bash
python3 --version
```

### Step 2: Install Dependencies

Open terminal/command prompt in the project folder and run:

```bash
pip install -r requirements.txt
```

Or if using Python 3:
```bash
pip3 install -r requirements.txt
```

### Step 3: Test the Setup

Run the test script to verify everything works:

```bash
python test_sample.py
```

This will test the data extraction without needing an audio file.

### Step 4: Process Your First Audio File

```bash
python main.py your_audio_file.mp3
```

Replace `your_audio_file.mp3` with your actual audio file path.

### Step 5: Start the Web Server (For 24/7 Operation)

```bash
python web_server.py
```

Then open your browser and go to: http://localhost:5000

---

## 📝 DETAILED SETUP FOR WEB SERVER DEPLOYMENT

### Option A: Simple Local Server

1. **Install Flask** (if not already installed):
```bash
pip install flask
```

2. **Start the server**:
```bash
python web_server.py
```

3. **Access the web interface**:
   - Open browser: http://localhost:5000
   - Upload audio files through the web interface
   - Download CSV results

### Option B: Production Server with Gunicorn (Linux)

1. **Install Gunicorn**:
```bash
pip install gunicorn
```

2. **Run with Gunicorn**:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 web_server:app
```

3. **Run in background**:
```bash
nohup gunicorn -w 4 -b 0.0.0.0:5000 web_server:app > server.log 2>&1 &
```

### Option C: 24/7 Service with systemd (Linux Server)

1. **Create service file**:
```bash
sudo nano /etc/systemd/system/voice-extractor.service
```

2. **Add this content** (replace paths with your actual paths):
```ini
[Unit]
Description=Voice to CSV Extractor Web Server
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/path/to/voice-to-csv-extractor
Environment="PATH=/usr/bin:/usr/local/bin"
ExecStart=/usr/bin/python3 /path/to/voice-to-csv-extractor/web_server.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

3. **Enable and start the service**:
```bash
sudo systemctl daemon-reload
sudo systemctl enable voice-extractor
sudo systemctl start voice-extractor
```

4. **Check status**:
```bash
sudo systemctl status voice-extractor
```

5. **View logs**:
```bash
sudo journalctl -u voice-extractor -f
```

### Option D: Using Screen (Simple Background Process)

1. **Install screen** (if not installed):
```bash
sudo apt-get install screen  # Ubuntu/Debian
sudo yum install screen      # CentOS/RHEL
```

2. **Start a screen session**:
```bash
screen -S voice-extractor
```

3. **Run the server**:
```bash
python web_server.py
```

4. **Detach from screen** (server keeps running):
   - Press `Ctrl+A` then `D`

5. **Reattach to screen**:
```bash
screen -r voice-extractor
```

---

## 🔧 GOOGLE SHEETS SETUP (Optional)

### Step 1: Create Google Cloud Project

1. Go to https://console.cloud.google.com/
2. Click "Create Project"
3. Name it "Voice Extractor" and click "Create"

### Step 2: Enable Google Sheets API

1. In the project, go to "APIs & Services" > "Library"
2. Search for "Google Sheets API"
3. Click on it and click "Enable"

### Step 3: Create Service Account

1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "Service Account"
3. Name it "voice-extractor-sa"
4. Click "Create and Continue"
5. Skip optional steps and click "Done"

### Step 4: Create and Download Key

1. Click on the service account you just created
2. Go to "Keys" tab
3. Click "Add Key" > "Create New Key"
4. Choose "JSON" format
5. Click "Create" - a JSON file will download

### Step 5: Setup in Project

1. Rename the downloaded file to `credentials.json`
2. Move it to the `voice-to-csv-extractor` folder
3. Open the JSON file and find the `client_email` field
4. Copy that email address

### Step 6: Share Google Sheet

1. Open your Google Sheet: https://docs.google.com/spreadsheets/d/1HvnHvjG_1i0ci4AWhP6gIx9qcLdOM1ir9HVTq0atubM/edit
2. Click "Share" button
3. Paste the service account email
4. Give it "Editor" permission
5. Click "Send"

### Step 7: Verify Setup

Run the test:
```bash
python test_sample.py
```

If Google Sheets is configured correctly, data will be synced automatically.

---

## 🌐 ACCESSING FROM INTERNET

### Option 1: Using ngrok (Easiest for Testing)

1. **Install ngrok**: https://ngrok.com/download
2. **Run your server**:
```bash
python web_server.py
```
3. **In another terminal, run ngrok**:
```bash
ngrok http 5000
```
4. **Copy the public URL** (e.g., https://abc123.ngrok.io)
5. **Share this URL** - anyone can access your server

### Option 2: Port Forwarding (Home Network)

1. Find your router's IP (usually 192.168.1.1)
2. Login to router admin panel
3. Find "Port Forwarding" settings
4. Forward external port 5000 to your computer's local IP port 5000
5. Find your public IP: https://whatismyipaddress.com/
6. Access via: http://YOUR_PUBLIC_IP:5000

### Option 3: Cloud Hosting (Professional)

**Deploy to DigitalOcean/AWS/Heroku:**

1. Create a server/droplet
2. SSH into the server
3. Clone/upload your project
4. Install dependencies
5. Run with systemd or gunicorn
6. Configure firewall to allow port 5000

---

## 📊 USAGE EXAMPLES

### Example 1: Process Single File
```bash
python main.py recording.mp3
```

### Example 2: Process Multiple Files
```bash
python main.py ./recordings/
```

### Example 3: Web Interface
1. Start server: `python web_server.py`
2. Open browser: http://localhost:5000
3. Upload audio file
4. Download CSV

### Example 4: API Usage (curl)
```bash
# Upload audio file
curl -X POST -F "audio=@recording.mp3" http://localhost:5000/upload

# Download CSV
curl -O http://localhost:5000/download
```

---

## 🐛 TROUBLESHOOTING

### Problem: "pip: command not found"
**Solution**: Use `pip3` instead of `pip`

### Problem: "Permission denied"
**Solution**: Use `sudo` or run as administrator

### Problem: "Module not found"
**Solution**: 
```bash
pip install -r requirements.txt --user
```

### Problem: "API key invalid"
**Solution**: Check `.env` file has correct API key

### Problem: "Port 5000 already in use"
**Solution**: 
1. Find process: `lsof -i :5000` (Mac/Linux) or `netstat -ano | findstr :5000` (Windows)
2. Kill process or change port in `web_server.py`

### Problem: "Audio file too large"
**Solution**: 
- Compress audio file
- Split into smaller chunks
- Use lower quality audio

### Problem: "Google Sheets not syncing"
**Solution**:
1. Check `credentials.json` exists
2. Verify service account email has access to sheet
3. Check spreadsheet ID in `.env` file

---

## 📦 WHAT TO SEND TO YOUR SENIOR

Send these files/folders:
```
voice-to-csv-extractor/
├── main.py
├── web_server.py
├── transcriber.py
├── data_extractor.py
├── csv_handler.py
├── sheets_handler.py
├── config.py
├── requirements.txt
├── .env
├── README.md
├── SETUP_GUIDE.md
└── test_sample.py
```

**Instructions for your senior:**
1. "Install dependencies: `pip install -r requirements.txt`"
2. "Test setup: `python test_sample.py`"
3. "Start server: `python web_server.py`"
4. "Access at: http://localhost:5000"

For web server deployment, they can use:
- **Simple**: `python web_server.py`
- **Production**: `gunicorn -w 4 -b 0.0.0.0:5000 web_server:app`
- **24/7 Service**: Use systemd (see Option C above)

---

## ✅ CHECKLIST

- [ ] Python installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] API key configured in `.env` file
- [ ] Test script runs successfully (`python test_sample.py`)
- [ ] Can process audio file (`python main.py test.mp3`)
- [ ] Web server starts (`python web_server.py`)
- [ ] Can access web interface (http://localhost:5000)
- [ ] (Optional) Google Sheets configured
- [ ] (Optional) Server deployed for 24/7 operation

---

## 🎯 NEXT STEPS

1. **Test locally first**: Use `test_sample.py` and `main.py`
2. **Try web interface**: Start `web_server.py` and test upload
3. **Deploy to server**: Use one of the deployment options above
4. **Monitor logs**: Check `app.log` for any issues
5. **Setup Google Sheets**: Follow Google Sheets setup if needed

---

## 📞 QUICK REFERENCE

| Command | Purpose |
|---------|---------|
| `python test_sample.py` | Test without audio file |
| `python main.py audio.mp3` | Process single audio file |
| `python main.py ./folder/` | Process all audio in folder |
| `python web_server.py` | Start web server |
| `gunicorn -w 4 -b 0.0.0.0:5000 web_server:app` | Production server |

---

**You're all set! 🎉**

If you encounter any issues, check the `app.log` file for detailed error messages.
