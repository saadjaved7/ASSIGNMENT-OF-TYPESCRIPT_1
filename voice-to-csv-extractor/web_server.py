"""
Web server for Voice to CSV Extractor
Allows uploading audio files via HTTP and downloading CSV results
"""
from flask import Flask, request, jsonify, send_file, render_template_string
import os
import logging
from werkzeug.utils import secure_filename
from main import VoiceToCSVExtractor
from config import CSV_OUTPUT_FILE, SUPPORTED_AUDIO_FORMATS

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 25 * 1024 * 1024  # 25MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create uploads folder
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize extractor
try:
    extractor = VoiceToCSVExtractor()
    logger.info("Voice to CSV Extractor initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize extractor: {str(e)}")
    extractor = None


# HTML template for web interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Voice to CSV Extractor</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            text-align: center;
        }
        .upload-area {
            border: 2px dashed #ccc;
            border-radius: 10px;
            padding: 40px;
            text-align: center;
            margin: 20px 0;
            cursor: pointer;
        }
        .upload-area:hover {
            border-color: #4CAF50;
            background-color: #f9f9f9;
        }
        input[type="file"] {
            display: none;
        }
        .btn {
            background-color: #4CAF50;
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            margin: 10px 5px;
        }
        .btn:hover {
            background-color: #45a049;
        }
        .btn-secondary {
            background-color: #008CBA;
        }
        .btn-secondary:hover {
            background-color: #007399;
        }
        .status {
            margin: 20px 0;
            padding: 15px;
            border-radius: 5px;
            display: none;
        }
        .status.success {
            background-color: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        .status.error {
            background-color: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        .status.processing {
            background-color: #d1ecf1;
            color: #0c5460;
            border: 1px solid #bee5eb;
        }
        .file-info {
            margin: 10px 0;
            color: #666;
        }
        .features {
            margin: 30px 0;
        }
        .feature-item {
            padding: 10px;
            margin: 5px 0;
            background-color: #f9f9f9;
            border-left: 4px solid #4CAF50;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎤 Voice to CSV Business Data Extractor</h1>
        
        <div class="features">
            <h3>Extracted Data Fields:</h3>
            <div class="feature-item">📅 Date</div>
            <div class="feature-item">👤 Customer Name</div>
            <div class="feature-item">📞 Phone Number</div>
            <div class="feature-item">📦 Items/Products</div>
            <div class="feature-item">💰 Payment Received</div>
            <div class="feature-item">💳 Remaining Balance</div>
            <div class="feature-item">💵 Total Amount</div>
            <div class="feature-item">📊 Profit/Loss</div>
            <div class="feature-item">💳 Payment Method</div>
            <div class="feature-item">📝 Notes</div>
        </div>
        
        <form id="uploadForm" enctype="multipart/form-data">
            <div class="upload-area" onclick="document.getElementById('audioFile').click()">
                <p>📁 Click to select audio file</p>
                <p style="font-size: 12px; color: #666;">Supported: MP3, WAV, M4A, WEBM (Max 25MB)</p>
                <input type="file" id="audioFile" name="audio" accept="audio/*" onchange="handleFileSelect(event)">
            </div>
            
            <div class="file-info" id="fileInfo"></div>
            
            <div style="text-align: center;">
                <button type="submit" class="btn">🚀 Process Audio</button>
                <button type="button" class="btn btn-secondary" onclick="downloadCSV()">📥 Download CSV</button>
            </div>
        </form>
        
        <div class="status" id="status"></div>
    </div>
    
    <script>
        function handleFileSelect(event) {
            const file = event.target.files[0];
            if (file) {
                const fileInfo = document.getElementById('fileInfo');
                fileInfo.innerHTML = `Selected: <strong>${file.name}</strong> (${(file.size / 1024 / 1024).toFixed(2)} MB)`;
            }
        }
        
        document.getElementById('uploadForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const fileInput = document.getElementById('audioFile');
            const statusDiv = document.getElementById('status');
            
            if (!fileInput.files[0]) {
                showStatus('Please select an audio file', 'error');
                return;
            }
            
            const formData = new FormData();
            formData.append('audio', fileInput.files[0]);
            
            showStatus('Processing audio... This may take a minute.', 'processing');
            
            try {
                const response = await fetch('/upload', {
                    method: 'POST',
                    body: formData
                });
                
                const result = await response.json();
                
                if (response.ok) {
                    showStatus('✅ Success! Data extracted and saved to CSV.', 'success');
                    fileInput.value = '';
                    document.getElementById('fileInfo').innerHTML = '';
                } else {
                    showStatus('❌ Error: ' + result.message, 'error');
                }
            } catch (error) {
                showStatus('❌ Error: ' + error.message, 'error');
            }
        });
        
        function showStatus(message, type) {
            const statusDiv = document.getElementById('status');
            statusDiv.textContent = message;
            statusDiv.className = 'status ' + type;
            statusDiv.style.display = 'block';
            
            if (type === 'success') {
                setTimeout(() => {
                    statusDiv.style.display = 'none';
                }, 5000);
            }
        }
        
        async function downloadCSV() {
            try {
                const response = await fetch('/download');
                if (response.ok) {
                    const blob = await response.blob();
                    const url = window.URL.createObjectURL(blob);
                    const a = document.createElement('a');
                    a.href = url;
                    a.download = 'business_data.csv';
                    document.body.appendChild(a);
                    a.click();
                    window.URL.revokeObjectURL(url);
                    document.body.removeChild(a);
                    showStatus('✅ CSV downloaded successfully', 'success');
                } else {
                    showStatus('❌ No CSV file available yet', 'error');
                }
            } catch (error) {
                showStatus('❌ Error downloading CSV: ' + error.message, 'error');
            }
        }
    </script>
</body>
</html>
"""


@app.route('/')
def index():
    """Serve the web interface"""
    return render_template_string(HTML_TEMPLATE)


@app.route('/upload', methods=['POST'])
def upload_audio():
    """Handle audio file upload and processing"""
    try:
        # Check if extractor is initialized
        if not extractor:
            return jsonify({
                'status': 'error',
                'message': 'Extractor not initialized. Check API key configuration.'
            }), 500
        
        # Check if file is present
        if 'audio' not in request.files:
            return jsonify({
                'status': 'error',
                'message': 'No audio file provided'
            }), 400
        
        file = request.files['audio']
        
        # Check if file is selected
        if file.filename == '':
            return jsonify({
                'status': 'error',
                'message': 'No file selected'
            }), 400
        
        # Validate file extension
        file_ext = os.path.splitext(file.filename)[1].lower()
        if file_ext not in SUPPORTED_AUDIO_FORMATS:
            return jsonify({
                'status': 'error',
                'message': f'Unsupported file format. Supported: {", ".join(SUPPORTED_AUDIO_FORMATS)}'
            }), 400
        
        # Save file temporarily
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        logger.info(f"Processing uploaded file: {filename}")
        
        # Process the audio file
        success = extractor.process_audio_file(filepath)
        
        # Clean up temporary file
        try:
            os.remove(filepath)
        except Exception as e:
            logger.warning(f"Failed to remove temporary file: {str(e)}")
        
        if success:
            return jsonify({
                'status': 'success',
                'message': 'Audio processed and data extracted successfully'
            }), 200
        else:
            return jsonify({
                'status': 'error',
                'message': 'Failed to process audio file. Check logs for details.'
            }), 500
    
    except Exception as e:
        logger.error(f"Error in upload endpoint: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/download', methods=['GET'])
def download_csv():
    """Download the CSV file"""
    try:
        if os.path.exists(CSV_OUTPUT_FILE):
            return send_file(
                CSV_OUTPUT_FILE,
                mimetype='text/csv',
                as_attachment=True,
                download_name='business_data.csv'
            )
        else:
            return jsonify({
                'status': 'error',
                'message': 'CSV file not found. Process some audio files first.'
            }), 404
    
    except Exception as e:
        logger.error(f"Error in download endpoint: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'extractor_initialized': extractor is not None
    }), 200


if __name__ == '__main__':
    print("=" * 60)
    print("Voice to CSV Extractor - Web Server")
    print("=" * 60)
    print()
    print("Server starting on http://0.0.0.0:5000")
    print("Open your browser and navigate to http://localhost:5000")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    
    app.run(host='0.0.0.0', port=5000, debug=False)
