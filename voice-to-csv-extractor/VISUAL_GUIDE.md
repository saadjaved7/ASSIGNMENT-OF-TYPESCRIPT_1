# 📸 VISUAL STEP-BY-STEP GUIDE

## 🎯 Complete Workflow

```
┌─────────────────┐
│  Voice Message  │  (MP3, WAV, M4A, etc.)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Upload File    │  (via Web or Command Line)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Whisper AI     │  (Speech to Text)
│  Transcription  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  GPT Model      │  (Extract Business Data)
│  Data Extract   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Save to CSV    │  business_data.csv
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Google Sheets  │  (Optional Sync)
└─────────────────┘
```

---

## 🚀 Method 1: Web Interface (EASIEST)

### Step 1: Start Server
```bash
cd voice-to-csv-extractor
python3 web_server.py
```

**You'll see:**
```
==========================================
Voice to CSV Extractor - Web Server
==========================================

Server starting on http://0.0.0.0:5000
Open your browser and navigate to http://localhost:5000

Press Ctrl+C to stop the server
==========================================
```

### Step 2: Open Browser
```
http://localhost:5000
```

**You'll see a web page with:**
```
┌──────────────────────────────────────┐
│  🎤 Voice to CSV Business Data       │
│     Extractor                        │
├──────────────────────────────────────┤
│                                      │
│  Extracted Data Fields:              │
│  📅 Date                             │
│  👤 Customer Name                    │
│  📞 Phone Number                     │
│  📦 Items/Products                   │
│  💰 Payment Received                 │
│  💳 Remaining Balance                │
│  💵 Total Amount                     │
│  📊 Profit/Loss                      │
│  💳 Payment Method                   │
│  📝 Notes                            │
│                                      │
├──────────────────────────────────────┤
│                                      │
│  ┌────────────────────────────────┐ │
│  │  📁 Click to select audio file │ │
│  │  Supported: MP3, WAV, M4A      │ │
│  └────────────────────────────────┘ │
│                                      │
│  [🚀 Process Audio] [📥 Download CSV]│
│                                      │
└──────────────────────────────────────┘
```

### Step 3: Upload Audio
1. Click the upload area
2. Select your audio file
3. Click "🚀 Process Audio"
4. Wait for processing (30-60 seconds)
5. See success message: "✅ Success! Data extracted and saved to CSV"

### Step 4: Download Results
Click "📥 Download CSV" to get your data!

---

## 💻 Method 2: Command Line

### Process Single File
```bash
python3 main.py customer_call.mp3
```

**Output:**
```
============================================================
Voice to CSV Business Data Extractor
============================================================

Processing audio file: customer_call.mp3
Step 1: Transcribing audio...
Transcription: Hello, this is regarding the order...

Step 2: Extracting business data...
Extracted data: {'Customer_Name': 'John Smith', ...}

Step 3: Saving to CSV...
Data saved to CSV: business_data.csv

✓ Successfully processed: customer_call.mp3
✓ Data saved to: business_data.csv
```

### Process Multiple Files
```bash
python3 main.py ./recordings/
```

**Output:**
```
Found 5 audio files in ./recordings/

Processing: call1.mp3
✓ Successfully processed: call1.mp3

Processing: call2.mp3
✓ Successfully processed: call2.mp3

...

Processed 5/5 files successfully
✓ Data saved to: business_data.csv
```

---

## 📊 CSV Output Example

**business_data.csv:**
```
Date,Customer_Name,Phone_Number,Items_Products,Payment_Received,Remaining_Balance,Total_Amount,Profit,Loss,Payment_Method,Notes,Entry_Time
2024-11-09,John Smith,555-1234,"3 laptops, 2 monitors",2000,1500,3500,500,,credit card,Delivery by Friday,2024-11-09 13:00:00
2024-11-09,Jane Doe,555-5678,"5 phones",1000,0,1000,200,,cash,Picked up today,2024-11-09 13:05:00
```

**Opens in Excel/Google Sheets like:**
```
┌────────────┬───────────────┬──────────────┬─────────────────────┬──────────────────┐
│ Date       │ Customer_Name │ Phone_Number │ Items_Products      │ Payment_Received │
├────────────┼───────────────┼──────────────┼─────────────────────┼──────────────────┤
│ 2024-11-09 │ John Smith    │ 555-1234     │ 3 laptops, 2 monitors│ 2000            │
│ 2024-11-09 │ Jane Doe      │ 555-5678     │ 5 phones            │ 1000            │
└────────────┴───────────────┴──────────────┴─────────────────────┴──────────────────┘
```

---

## 🧪 Testing (Before Using Real Audio)

```bash
python3 test_sample.py
```

**Output:**
```
============================================================
Testing Voice to CSV Extractor
============================================================

Sample Transcription:
------------------------------------------------------------
Hello, this is regarding the order from yesterday. 
The customer name is John Smith and his phone number is 555-1234.
He ordered 3 laptops and 2 monitors for a total of $3500.
He paid $2000 today by credit card, so the remaining balance is $1500.
We made a profit of $500 on this sale.
Please note that he wants delivery by next Friday.
------------------------------------------------------------

Step 1: Testing Data Extraction...
✓ Data extraction successful!

Extracted Data:
------------------------------------------------------------
Date: 
Customer_Name: John Smith
Phone_Number: 555-1234
Items_Products: 3 laptops, 2 monitors
Payment_Received: 2000
Remaining_Balance: 1500
Total_Amount: 3500
Profit: 500
Loss: 
Payment_Method: credit card
Notes: Delivery by next Friday
------------------------------------------------------------

Step 2: Testing CSV Handler...
✓ CSV handler successful!
✓ Test data saved to: test_output.csv

============================================================
✓ All tests passed successfully!
============================================================

Next Steps:
1. Test with actual audio file: python main.py your_audio.mp3
2. Start web server: python web_server.py
```

---

## 🌐 For 24/7 Web Server (Your Senior's Part)

### Simple Background Process
```bash
# Start in background
nohup python3 web_server.py > server.log 2>&1 &

# Check if running
ps aux | grep web_server

# View logs
tail -f server.log

# Stop server
pkill -f web_server.py
```

### Production with Gunicorn
```bash
# Install
pip install gunicorn

# Run
gunicorn -w 4 -b 0.0.0.0:5000 web_server:app

# Background
nohup gunicorn -w 4 -b 0.0.0.0:5000 web_server:app > server.log 2>&1 &
```

### Access from Internet (Using ngrok)
```bash
# Terminal 1: Start server
python3 web_server.py

# Terminal 2: Start ngrok
ngrok http 5000

# You'll get a public URL like:
# https://abc123.ngrok.io
# Share this URL with anyone!
```

---

## 📁 File Locations

```
voice-to-csv-extractor/
│
├── 📄 START_HERE.md          ← Read this first!
├── 📄 VISUAL_GUIDE.md        ← You are here!
├── 📄 QUICK_START.md         ← Quick setup
├── 📄 FOR_YOUR_SENIOR.md     ← Deployment guide
│
├── 🐍 Python Files:
│   ├── main.py               ← CLI app
│   ├── web_server.py         ← Web server (RUN THIS!)
│   ├── test_sample.py        ← Test script
│   ├── transcriber.py        ← Whisper integration
│   ├── data_extractor.py     ← AI data extraction
│   ├── csv_handler.py        ← CSV operations
│   └── sheets_handler.py     ← Google Sheets sync
│
├── ⚙️ Configuration:
│   ├── config.py             ← Settings
│   ├── .env                  ← API keys (ALREADY SET!)
│   └── requirements.txt      ← Dependencies
│
└── 📊 Output:
    ├── business_data.csv     ← Your extracted data!
    └── app.log               ← Application logs
```

---

## 🎯 Quick Reference Card

```
┌─────────────────────────────────────────────────────┐
│  QUICK COMMANDS                                     │
├─────────────────────────────────────────────────────┤
│  Test Setup:                                        │
│  $ python3 test_sample.py                           │
│                                                     │
│  Process Audio:                                     │
│  $ python3 main.py audio.mp3                        │
│                                                     │
│  Start Web Server:                                  │
│  $ python3 web_server.py                            │
│  → Open: http://localhost:5000                      │
│                                                     │
│  View CSV:                                          │
│  $ cat business_data.csv                            │
│  $ open business_data.csv                           │
│                                                     │
│  View Logs:                                         │
│  $ tail -f app.log                                  │
└─────────────────────────────────────────────────────┘
```

---

## ✅ Success Checklist

- [ ] Tested with `python3 test_sample.py` ✓
- [ ] Started web server with `python3 web_server.py`
- [ ] Opened browser at http://localhost:5000
- [ ] Uploaded test audio file
- [ ] Saw success message
- [ ] Downloaded CSV file
- [ ] Opened CSV in Excel/Sheets
- [ ] Verified data is correct

---

## 🎉 You're All Set!

Everything is ready. Just run:
```bash
python3 web_server.py
```

And start processing your voice messages! 🚀

---

**Questions? Check the other documentation files!**
- `START_HERE.md` - Overview
- `QUICK_START.md` - Fast setup
- `SETUP_GUIDE.md` - Detailed guide
- `FOR_YOUR_SENIOR.md` - Deployment
- `README.md` - Full docs
