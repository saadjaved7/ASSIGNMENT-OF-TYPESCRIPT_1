# 📋 DEPLOYMENT INSTRUCTIONS FOR WEB SERVER

## Overview

This is a Python application that processes voice messages and extracts business data to CSV files.

**Technology Stack:**
- Python 3.9+
- Flask (Web Framework)
- OpenRouter API (Whisper + GPT)
- Pandas (CSV handling)

## Quick Deploy

### Option 1: Simple Development Server

```bash
# Install dependencies
python3 -m pip install -r requirements.txt

# Start server
python3 web_server.py
```

Server will run on: `http://0.0.0.0:5000`

### Option 2: Production with Gunicorn

```bash
# Install Gunicorn
pip install gunicorn

# Run with 4 workers
gunicorn -w 4 -b 0.0.0.0:5000 web_server:app

# Or run in background
nohup gunicorn -w 4 -b 0.0.0.0:5000 web_server:app > server.log 2>&1 &
```

### Option 3: Systemd Service (24/7 Operation)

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
ExecStart=/usr/bin/python3 /path/to/voice-to-csv-extractor/web_server.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable voice-extractor
sudo systemctl start voice-extractor
sudo systemctl status voice-extractor
```

## Server Requirements

- **Python**: 3.9 or higher
- **RAM**: Minimum 512MB, Recommended 1GB
- **Disk**: 100MB for application + space for CSV files
- **Network**: Internet access for API calls
- **Ports**: 5000 (or configure as needed)

## Environment Variables

The `.env` file contains:
```
OPENROUTER_API_KEY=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
GOOGLE_SHEETS_ID=1HvnHvjG_1i0ci4AWhP6gIx9qcLdOM1ir9HVTq0atubM
```

## API Endpoints

### Web Interface
- `GET /` - Web UI for uploading files

### API Endpoints
- `POST /upload` - Upload audio file for processing
  - Form data: `audio` (file)
  - Returns: JSON with status
  
- `GET /download` - Download CSV file
  - Returns: CSV file

- `GET /health` - Health check
  - Returns: JSON with status

## Testing

```bash
# Test the setup
python3 test_sample.py

# Test with curl
curl -X POST -F "audio=@test.mp3" http://localhost:5000/upload
curl -O http://localhost:5000/download
```

## Monitoring

### Logs
- Application logs: `app.log`
- Server logs: Check systemd journal or nohup output

```bash
# View logs
tail -f app.log

# For systemd
sudo journalctl -u voice-extractor -f
```

### Health Check
```bash
curl http://localhost:5000/health
```

## Security Considerations

1. **API Key**: Already configured in `.env` file
2. **File Upload**: Limited to 25MB
3. **CORS**: Not configured (add if needed for external access)
4. **HTTPS**: Use nginx/Apache reverse proxy for SSL

## Nginx Reverse Proxy (Optional)

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        client_max_body_size 25M;
    }
}
```

## Scaling

For high traffic:
1. Increase Gunicorn workers: `-w 8`
2. Use load balancer (nginx)
3. Consider async processing with Celery
4. Use Redis for queue management

## Backup

Important files to backup:
- `business_data.csv` - Main output file
- `.env` - Configuration
- `app.log` - Logs

```bash
# Backup script
tar -czf backup-$(date +%Y%m%d).tar.gz business_data.csv .env app.log
```

## Troubleshooting

### Server won't start
```bash
# Check if port is in use
lsof -i :5000

# Check Python version
python3 --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### High memory usage
- Reduce Gunicorn workers
- Check for memory leaks in logs
- Restart service periodically

### API errors
- Check API key in `.env`
- Verify internet connectivity
- Check OpenRouter API status

## Cost Estimation

**OpenRouter API Costs:**
- Whisper (transcription): ~$0.006 per minute of audio
- GPT-4o-mini (extraction): ~$0.0001 per request

**Example:**
- 100 audio files/day (avg 2 min each)
- Cost: ~$1.20/day or ~$36/month

## Support

For issues:
1. Check `app.log` for errors
2. Verify API key is valid
3. Test with `test_sample.py`
4. Check server resources (CPU, RAM, disk)

## File Structure

```
voice-to-csv-extractor/
├── main.py              # CLI application
├── web_server.py        # Web server (THIS IS WHAT YOU RUN)
├── transcriber.py       # Whisper integration
├── data_extractor.py    # Data extraction logic
├── csv_handler.py       # CSV file handling
├── sheets_handler.py    # Google Sheets integration
├── config.py            # Configuration
├── requirements.txt     # Dependencies
├── .env                 # Environment variables (API keys)
├── business_data.csv    # Output file (created automatically)
└── app.log             # Application logs
```

## Quick Start Commands

```bash
# 1. Install
pip install -r requirements.txt

# 2. Test
python3 test_sample.py

# 3. Run (Development)
python3 web_server.py

# 4. Run (Production)
gunicorn -w 4 -b 0.0.0.0:5000 web_server:app
```

## Done!

The application is ready for deployment. Choose the deployment option that fits your infrastructure.

For 24/7 operation, use **Option 3 (Systemd Service)** or **Option 2 (Gunicorn with nohup)**.
