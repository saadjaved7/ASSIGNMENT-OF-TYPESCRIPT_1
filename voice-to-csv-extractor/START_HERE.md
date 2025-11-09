# 🎯 START HERE - Voice to CSV Extractor

## ✅ What You Have

A complete Python application that:
1. **Converts voice messages to text** (using Whisper AI)
2. **Extracts business data** (customer names, payments, products, etc.)
3. **Saves to CSV file** (opens in Excel/Google Sheets)
4. **Web interface** (upload files via browser)
5. **Google Sheets sync** (optional)

## 🚀 FASTEST WAY TO START

### Step 1: Test It Works (30 seconds)
```bash
cd voice-to-csv-extractor
python3 test_sample.py
```

✅ You should see: "All tests passed successfully!"

### Step 2: Start Web Server (10 seconds)
```bash
python3 web_server.py
```

### Step 3: Open Browser
Go to: **http://localhost:5000**

Upload an audio file and see the magic! 🎉

---

## 📚 Documentation Files

| File | For Who | What's Inside |
|------|---------|---------------|
| **QUICK_START.md** | You | Simple 3-step setup |
| **FOR_YOUR_SENIOR.md** | Your Senior | Web server deployment guide |
| **SETUP_GUIDE.md** | Both | Detailed setup instructions |
| **README.md** | Both | Complete documentation |

---

## 🎤 How to Use

### Method 1: Command Line
```bash
# Process one audio file
python3 main.py voice_message.mp3

# Process all files in a folder
python3 main.py ./recordings/
```

### Method 2: Web Interface (Recommended)
```bash
# Start server
python3 web_server.py

# Open browser: http://localhost:5000
# Upload audio files
# Download CSV results
```

---

## 📊 What Gets Extracted

From your voice messages:
- 📅 Date
- 👤 Customer Name  
- 📞 Phone Number
- 📦 Items/Products
- 💰 Payment Received
- 💳 Remaining Balance
- 💵 Total Amount
- 📈 Profit
- 📉 Loss
- 💳 Payment Method
- 📝 Notes

All saved to: **business_data.csv**

---

## 🎯 For Your Senior (Web Server)

**Send them:**
1. The entire `voice-to-csv-extractor` folder
2. Tell them to read: `FOR_YOUR_SENIOR.md`

**They need to run:**
```bash
# Install dependencies
pip install -r requirements.txt

# Start server (Simple)
python3 web_server.py

# OR Production (24/7)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_server:app
```

That's it! Server will run on port 5000.

---

## ✅ Already Configured

✅ OpenRouter API Key (in `.env` file)  
✅ Google Sheets ID (in `.env` file)  
✅ All Python code ready  
✅ Web interface ready  
✅ CSV export ready  

**You don't need to configure anything!**

---

## 🔧 Supported Audio Formats

- ✅ MP3
- ✅ WAV
- ✅ M4A
- ✅ WEBM
- ✅ MP4
- ✅ MPEG

Max size: 25MB per file

---

## 🐛 If Something Goes Wrong

### "pip not found"
```bash
python3 -m ensurepip --user
```

### "Module not found"
```bash
python3 -m pip install -r requirements.txt --user
```

### "Port 5000 in use"
Edit `web_server.py`, change line:
```python
app.run(host='0.0.0.0', port=5000)
```
to:
```python
app.run(host='0.0.0.0', port=8000)
```

---

## 📁 Project Structure

```
voice-to-csv-extractor/
├── 📄 START_HERE.md          ← You are here!
├── 📄 QUICK_START.md          ← Quick setup guide
├── 📄 FOR_YOUR_SENIOR.md      ← Deployment guide
├── 📄 SETUP_GUIDE.md          ← Detailed instructions
├── 📄 README.md               ← Full documentation
│
├── 🐍 main.py                 ← CLI application
├── 🌐 web_server.py           ← Web server (run this!)
├── 🧪 test_sample.py          ← Test script
│
├── ⚙️ config.py               ← Configuration
├── 🔑 .env                    ← API keys (already set!)
├── 📋 requirements.txt        ← Dependencies
│
└── 📊 business_data.csv       ← Output (created automatically)
```

---

## 💡 Quick Commands

```bash
# Test setup
python3 test_sample.py

# Process audio file
python3 main.py audio.mp3

# Start web server
python3 web_server.py

# Start with script
./start_server.sh
```

---

## 🎉 You're Ready!

Everything is set up and tested. Just run:

```bash
python3 web_server.py
```

Then open: **http://localhost:5000**

Upload your first audio file and watch it extract the data! 🚀

---

## 📞 Need Help?

1. Check `app.log` for errors
2. Read `QUICK_START.md` for simple setup
3. Read `SETUP_GUIDE.md` for detailed help
4. Test with: `python3 test_sample.py`

---

**Good luck! You got this! 💪**
