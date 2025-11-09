# Voice to CSV Business Data Extractor

Automatically transcribe voice messages and extract business data (customer info, payments, transactions) to CSV files and Google Sheets.

## 🚀 Features

- **Speech-to-Text**: Transcribe audio files using OpenAI Whisper
- **AI Data Extraction**: Extract structured business data using GPT models
- **CSV Export**: Save data to CSV files automatically
- **Google Sheets Integration**: Optional sync with Google Sheets
- **Multiple Formats**: Supports MP3, WAV, M4A, WEBM, and more
- **Batch Processing**: Process multiple audio files at once

## 📋 Extracted Data Fields

- Date
- Customer Name
- Phone Number
- Items/Products
- Payment Received
- Remaining Balance
- Total Amount
- Profit
- Loss
- Payment Method
- Notes
- Entry Time (auto-generated)

## 🛠️ Installation

### Step 1: Install Python Dependencies

```bash
cd voice-to-csv-extractor
pip install -r requirements.txt
```

### Step 2: Configure API Keys

Edit the `.env` file with your API key:

```bash
OPENROUTER_API_KEY=sk-or-v1-your-api-key-here
```

Your API key is already configured: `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`

### Step 3: (Optional) Setup Google Sheets

To enable Google Sheets integration:

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Google Sheets API
4. Create a Service Account
5. Download the credentials JSON file
6. Save it as `credentials.json` in the project folder
7. Share your Google Sheet with the service account email

Your spreadsheet ID is already configured: `1HvnHvjG_1i0ci4AWhP6gIx9qcLdOM1ir9HVTq0atubM`

## 📖 Usage

### Process a Single Audio File

```bash
python main.py voice_message.mp3
```

### Process All Audio Files in a Directory

```bash
python main.py ./audio_files/
```

### Example

```bash
# Process a single file
python main.py customer_call.mp3

# Process multiple files
python main.py ./recordings/
```

## 📁 Output

- **CSV File**: `business_data.csv` (created automatically)
- **Log File**: `app.log` (for debugging)
- **Google Sheets**: Synced automatically if configured

## 🔧 Configuration

Edit `config.py` to customize:

- Output CSV filename
- Column names
- AI models used
- Logging settings

## 🌐 Deploying to Web Server

### For 24/7 Operation

#### Option 1: Simple Web Server with Flask

Create `web_server.py`:

```python
from flask import Flask, request, jsonify, send_file
import os
from main import VoiceToCSVExtractor

app = Flask(__name__)
extractor = VoiceToCSVExtractor()

@app.route('/upload', methods=['POST'])
def upload_audio():
    if 'audio' not in request.files:
        return jsonify({'error': 'No audio file'}), 400
    
    file = request.files['audio']
    filepath = f"temp_{file.filename}"
    file.save(filepath)
    
    success = extractor.process_audio_file(filepath)
    os.remove(filepath)
    
    if success:
        return jsonify({'status': 'success', 'message': 'Data extracted'})
    else:
        return jsonify({'status': 'error', 'message': 'Processing failed'}), 500

@app.route('/download', methods=['GET'])
def download_csv():
    return send_file('business_data.csv', as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

Install Flask:
```bash
pip install flask
```

Run the server:
```bash
python web_server.py
```

#### Option 2: Using Gunicorn (Production)

Install Gunicorn:
```bash
pip install gunicorn
```

Run with Gunicorn:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 web_server:app
```

#### Option 3: Using systemd (Linux Server)

Create `/etc/systemd/system/voice-extractor.service`:

```ini
[Unit]
Description=Voice to CSV Extractor
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/path/to/voice-to-csv-extractor
Environment="PATH=/usr/bin:/usr/local/bin"
ExecStart=/usr/bin/python3 web_server.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable voice-extractor
sudo systemctl start voice-extractor
```

## 🐛 Troubleshooting

### Issue: "OPENROUTER_API_KEY not found"
**Solution**: Make sure `.env` file exists and contains your API key

### Issue: "Audio file too large"
**Solution**: Audio files must be under 25MB. Split larger files or compress them

### Issue: "Google Sheets connection failed"
**Solution**: 
1. Check `credentials.json` exists
2. Verify service account has access to the spreadsheet
3. Check spreadsheet ID is correct

### Issue: "Transcription failed"
**Solution**: 
1. Check audio file format is supported
2. Verify API key is valid
3. Check internet connection

## 📝 Notes

- **API Costs**: OpenRouter charges per API call. Monitor your usage
- **Audio Quality**: Better audio quality = better transcription accuracy
- **Data Privacy**: Audio files are sent to OpenAI/OpenRouter for processing
- **Rate Limits**: Be aware of API rate limits for high-volume processing

## 🔐 Security

- Never commit `.env` file to version control
- Keep `credentials.json` secure
- Use environment variables for production deployment
- Regularly rotate API keys

## 📞 Support

For issues or questions:
1. Check the log file: `app.log`
2. Verify all dependencies are installed
3. Test with a small audio file first

## 📄 License

This project is for internal business use.
