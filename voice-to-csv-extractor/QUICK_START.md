# ⚡ QUICK START GUIDE

## 🎯 What This Does

This application:
1. Takes voice/audio messages as input
2. Converts speech to text using Whisper AI
3. Extracts business data (customer name, payments, products, etc.)
4. Saves everything to CSV file and optionally Google Sheets

## 🚀 3-Step Setup

### Step 1: Install Dependencies
```bash
cd voice-to-csv-extractor
python3 -m pip install -r requirements.txt --user
```

### Step 2: Test It Works
```bash
python3 test_sample.py
```

You should see: ✓ All tests passed successfully!

### Step 3: Start Using It

**Option A: Command Line (Process Audio Files)**
```bash
python3 main.py your_audio_file.mp3
```

**Option B: Web Interface (Upload via Browser)**
```bash
python3 web_server.py
```
Then open: http://localhost:5000

## 📝 What Gets Extracted

From your voice messages, the AI extracts:
- ✅ Date
- ✅ Customer Name
- ✅ Phone Number
- ✅ Items/Products
- ✅ Payment Received
- ✅ Remaining Balance
- ✅ Total Amount
- ✅ Profit
- ✅ Loss
- ✅ Payment Method
- ✅ Notes

## 📊 Output

All data is saved to: `business_data.csv`

You can open this in Excel, Google Sheets, or any spreadsheet software.

## 🌐 For Your Senior (Web Server Deployment)

Send them these files and instructions:

**Files to send:**
- The entire `voice-to-csv-extractor` folder

**Instructions:**
```bash
# 1. Install dependencies
python3 -m pip install -r requirements.txt

# 2. Test setup
python3 test_sample.py

# 3. Start server (Simple)
python3 web_server.py

# OR for production (24/7):
python3 -m pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_server:app
```

## 🔑 API Key Already Configured

Your OpenRouter API key is already set up in the `.env` file:
```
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
```

## 🎤 Supported Audio Formats

- MP3
- WAV
- M4A
- WEBM
- MP4
- MPEG
- MPGA

Maximum file size: 25MB

## 💡 Usage Examples

### Example 1: Single File
```bash
python3 main.py customer_call.mp3
```

### Example 2: Multiple Files
```bash
python3 main.py ./recordings/
```

### Example 3: Web Upload
1. Run: `python3 web_server.py`
2. Open browser: http://localhost:5000
3. Click to upload audio file
4. Click "Process Audio"
5. Download CSV when done

## 🐛 Troubleshooting

### "pip not found"
```bash
# Install pip first
python3 -m ensurepip --user
```

### "Module not found"
```bash
# Reinstall dependencies
python3 -m pip install -r requirements.txt --user --force-reinstall
```

### "API key invalid"
Check the `.env` file has your correct API key

### "Port 5000 in use"
Change port in `web_server.py` line: `app.run(host='0.0.0.0', port=5000)`
to: `app.run(host='0.0.0.0', port=8000)`

## 📞 Quick Commands Reference

| What You Want | Command |
|---------------|---------|
| Test setup | `python3 test_sample.py` |
| Process one file | `python3 main.py audio.mp3` |
| Process folder | `python3 main.py ./folder/` |
| Start web server | `python3 web_server.py` |
| View CSV | `cat business_data.csv` |

## ✅ Success Indicators

When everything works, you'll see:
- ✓ "Data extraction successful"
- ✓ "Data saved to CSV"
- ✓ New row in `business_data.csv`

## 🎉 You're Done!

The application is ready to use. Just run:
```bash
python3 web_server.py
```

And start uploading audio files!

---

**Need more help?** Check `SETUP_GUIDE.md` for detailed instructions.
