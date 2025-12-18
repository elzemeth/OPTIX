# OPTIX
## Optical Text eXtraction System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

**OPTIX** is a production-grade Optical Character Recognition (OCR) system designed for high-performance text extraction from images. Built with a modular architecture, it offers real-time processing, AI-powered text correction, and comprehensive database integration.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Architecture](#architecture)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Advanced Features](#advanced-features)
- [Database Schema](#database-schema)
- [Performance Optimizations](#performance-optimizations)
- [Development](#development)
- [Troubleshooting](#troubleshooting)

---

## Overview

OPTIX is a professional OCR solution that combines:

- **High-Performance OCR**: PaddleOCR integration with GPU acceleration support
- **AI-Powered Text Correction**: Google Gemini API for Turkish text processing
- **Scalable Architecture**: Modular design with clean separation of concerns
- **Production-Ready**: Comprehensive error handling, logging, and monitoring
- **Multi-Language Support**: Built-in support for multiple languages with extensible architecture

### Use Cases

- Document digitization and archival
- Real-time text extraction from camera feeds
- Automated data entry systems
- Quality control and verification systems
- Multi-language document processing

---

## Key Features

### Core Capabilities

#### 1. Advanced OCR Engine

- **PaddleOCR Integration**: Industry-leading OCR accuracy
- **GPU Acceleration**: CUDA support for RTX and other NVIDIA GPUs
- **Multi-Strategy Processing**: Configurable processing strategies (minimal, enhanced, original)
- **Smart Image Resizing**: Automatic optimization based on image size
- **Confidence Filtering**: Configurable threshold for result quality

#### 2. AI-Powered Text Processing

- **Character Correction**: Fixes Turkish character encoding issues (ç, ğ, ı, ö, ş, ü)
- **Meaning Correction**: Context-aware text correction using Gemini API
- **3-Version Storage**: Stores raw, character-corrected, and meaning-corrected versions
- **Configurable Processing**: Enable/disable correction types independently

#### 3. Database Integration

- **Supabase Integration**: Cloud-based PostgreSQL database
- **Row-Level Security (RLS)**: Secure data access policies
- **Batch Operations**: Efficient bulk inserts for high throughput
- **Indexed Queries**: Optimized database schema with strategic indexes

#### 4. Network Communication

- **Socket-Based Protocol**: Binary image transfer over TCP
- **Chunked Data Transfer**: Handles large images efficiently
- **Connection Management**: Graceful handling of client connections
- **Error Recovery**: Robust error handling and retry mechanisms

#### 5. Image Processing

- **Multiple Format Support**: JPEG, PNG, BMP, TIFF, RAW, CR2, NEF, ARW
- **High-Quality Capture**: Configurable camera resolution and frame rate
- **Automatic Cleanup**: Optional image cleanup after processing
- **Preprocessing Pipeline**: Denoising, contrast adjustment, sharpening

#### 6. Text Comparison & Analysis

- **Similarity Scoring**: SequenceMatcher-based text comparison
- **Change Detection**: Identifies added/removed text between images
- **Normalized Comparison**: Case-insensitive, whitespace-normalized comparison
- **Configurable Threshold**: Adjustable similarity threshold

---

## Technology Stack

### Core Technologies

| Technology | Version | Purpose |
|------------|--------|---------|
| **Python** | 3.9+ | Core programming language |
| **PaddleOCR** | 3.0+ | OCR engine with multi-language support |
| **PaddlePaddle** | 3.0+ | Deep learning framework (GPU/CPU) |
| **OpenCV** | 4.8+ | Image processing and computer vision |
| **NumPy** | 1.24+ | Numerical computations and array operations |

### Database & APIs

| Technology | Purpose |
|------------|---------|
| **Supabase** | PostgreSQL database with REST API |
| **Google Gemini API** | AI-powered text correction |
| **Requests** | HTTP client for API calls |

### Development Tools

| Tool | Purpose |
|------|---------|
| **setuptools** | Python package management |
| **Black** | Code formatting (88 char line length) |
| **isort** | Import sorting |
| **mypy** | Static type checking |
| **pytest** | Testing framework |

### Platform Support

- **Windows**: Full support with GPU acceleration
- **Linux**: Full support with GPU acceleration
- **macOS**: CPU-only support (PaddlePaddle limitation)

---

## Architecture

### System Architecture

```
┌────────────────────────────────────────────────────────────┐
│                      Client Application                    │
│                    (Image Source/Camera)                   │
└───────────────────────┬────────────────────────────────────┘
                        │ TCP Socket (Binary Data)
                        ▼
┌────────────────────────────────────────────────────────────┐
│                    OPTIX Server                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Network    │  │   Image      │  │     OCR      │      │
│  │   Handler    │→ │   Manager    │→ │   Engine     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│         │                  │                  │            │
│         └──────────────────┼──────────────────┘            │
│                            │                               │
│                            ▼                               │
│  ┌──────────────────────────────────────────┐              │
│  │      Text Processor (Gemini API)          │             │
│  └──────────────────────────────────────────┘              │
│                            │                               │
│                            ▼                               │
│  ┌──────────────────────────────────────────┐              │
│  │      Database (Supabase)                  │             │
│  └──────────────────────────────────────────┘              │
└────────────────────────────────────────────────────────────┘
```

### Module Structure

```
src/optix/
├── core/                   # Core functionality
│   ├── ocr.py              # OCR engine with PaddleOCR integration
│   └── camera.py           # Camera capture and management
│
├── network/                # Network communication
│   ├── server.py           # Main server orchestrator
│   └── handler.py          # Socket communication handler
│
├── database/               # Database integration
│   └── database.py         # Supabase client and operations
│
├── utils/                  # Utility modules
│   ├── image_manager.py    # Image file management
│   ├── text_processor.py   # Gemini API text correction
│   └── logging.py          # Logging configuration
│
└── config/                 # Configuration management
    └── config.py           # Centralized configuration
```

### Design Patterns

#### 1. Dependency Injection

- Configuration objects injected into components
- Enables easy testing and modularity

#### 2. Strategy Pattern

- OCR processing strategies: `minimal`, `enhanced`, `original`
- Configurable image processing pipelines

#### 3. Factory Pattern

- Mock OCR fallback when PaddleOCR unavailable
- Graceful degradation for development/testing

#### 4. Observer Pattern

- Logger-based event tracking
- Configurable logging levels and outputs

#### 5. Dataclass Pattern

- Type-safe configuration objects
- Clean data structures for OCR results

---

## Installation

### Prerequisites

- Python 3.9 or higher
- CUDA Toolkit (optional, for GPU acceleration)
- 4GB+ RAM recommended
- Internet connection (for initial model downloads)

### Quick Install

```bash
# Clone repository
git clone https://github.com/elzemeth/OPTIX.git
cd OPTIX

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### GPU Setup (Optional)

For NVIDIA GPU acceleration:

```bash
# Install CUDA-enabled PaddlePaddle
pip install paddlepaddle-gpu

# Verify GPU availability
python -c "import paddle; print(paddle.device.cuda.device_count())"
```

### Environment Configuration

```bash
# Copy example environment file
cp env.example .env

# Edit .env with your configuration
nano .env
```

---

## Configuration

### Environment Variables

#### Server Configuration

```bash
OPTIX_HOST=0.0.0.0              # Server bind address
OPTIX_PORT=5000                 # Server port
OPTIX_DEBUG=true                # Enable debug mode
```

#### OCR Configuration

```bash
OPTIX_OCR_LANG=en               # OCR language code
OPTIX_OCR_DEBUG=true            # OCR debug mode
OPTIX_TEXT_SIMILARITY_THRESHOLD=0.8  # Text similarity threshold (0.0-1.0)
```

#### Image Configuration

```bash
OPTIX_SAVE_DIR=received_images  # Image storage directory
OPTIX_AUTO_CLEANUP=false        # Auto-delete processed images
```

#### Database Configuration

```bash
DATABASE_ENABLED=true           # Enable Supabase integration
SUPABASE_URL=https://...        # Supabase project URL
SUPABASE_KEY=...                # Supabase API key
SUPABASE_TABLE=results          # Database table name
OPTIX_CREATED_BY=elzemeth       # User identifier
```

#### Text Processing Configuration

```bash
TEXT_PROCESSING_ENABLED=true    # Enable Gemini API processing
GEMINI_API_KEY=...              # Google Gemini API key
PROCESS_CHARACTER_CORRECTION=true   # Enable character correction
PROCESS_MEANING_CORRECTION=true     # Enable meaning correction
```

#### Logging Configuration

```bash
OPTIX_LOG_LEVEL=INFO            # Logging level (DEBUG, INFO, WARNING, ERROR)
OPTIX_LOG_FILE=true             # Enable file logging
```

### Configuration Classes

The system uses dataclasses for type-safe configuration:

```python
@dataclass
class OCRConfig:
    language: str = "en"
    confidence_threshold: float = 0.5
    text_similarity_threshold: float = 0.8
    results_file: str = "ocr_results.jsonl"
    num_threads: int = 4
```

---

## Usage

### Starting the Server

```bash
# Basic start
python main.py

# With custom host/port
python main.py --host 0.0.0.0 --port 8888

# Disable debug display
python main.py --no-display
```

### Client Integration

#### Python Client Example

```python
import socket
import cv2
import struct

def send_image_to_optix(image_path, host='localhost', port=5000):
    # Read image
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not read image: {image_path}")
    
    # Encode image
    _, img_encoded = cv2.imencode('.jpg', img)
    image_data = img_encoded.tobytes()
    
    # Connect to server
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port))
        
        # Send image size (4 bytes, big-endian)
        size_bytes = struct.pack('!I', len(image_data))
        client.sendall(size_bytes)
        
        # Send image data
        client.sendall(image_data)
        
        print("Image sent successfully")
```

#### Command Line Client (Future)

```bash
optix-client image.jpg --host localhost --port 5000
```

### Programmatic Usage

```python
from optix.config.config import config
from optix.network.server import OptixServer

# Create server instance
server = OptixServer(config)

# Start server
server.start()
```

---

## Advanced Features

### 1. OCR Processing Strategies

The system supports three processing strategies:

#### Minimal Strategy (Default)

- Resizes images exceeding 6000px max dimension
- Uses `INTER_AREA` interpolation for quality
- Fastest processing, good for most use cases

#### Enhanced Strategy

- Resizes images exceeding 4000px max dimension
- Advanced preprocessing pipeline:
  - High-quality resize with multiple passes
  - Denoising
  - Contrast enhancement
  - Sharpening
- Best quality, slower processing

#### Original Strategy

- No resizing, processes at original resolution
- Best for high-resolution images
- Slowest but highest accuracy

**Configuration:**

```python
config.image.ocr_processing_strategy = "minimal"  # or "enhanced" or "original"
```

### 2. Text Similarity Comparison

The system tracks text changes between consecutive images:

```python
comparison = ocr_processor.compare_with_last_result(current_result)

# Returns:
{
    "is_similar": bool,           # Similarity above threshold
    "similarity_score": float,    # 0.0-1.0 similarity score
    "text_changes": List[str],    # List of changes detected
    "has_new_text": bool,         # New text detected
    "has_removed_text": bool,     # Text removed
    "previous_text": str,         # Previous normalized text
    "current_text": str           # Current normalized text
}
```

**Similarity Algorithm:**

- Uses `difflib.SequenceMatcher` for text comparison
- Normalizes text (lowercase, whitespace cleanup)
- Configurable threshold (default: 0.8)

### 3. Graceful Degradation

The system includes multiple fallback mechanisms:

1. **PaddleOCR Timeout**: 15-second timeout with fallback to mock OCR
2. **Basic PaddleOCR**: Falls back to basic initialization if advanced fails
3. **Mock OCR**: Development/testing mode when PaddleOCR unavailable
4. **Database Fallback**: Continues processing if database unavailable
5. **Text Processing Fallback**: Uses raw text if Gemini API unavailable

### 4. Image Preprocessing Pipeline

When `enable_preprocessing=True`:

1. **Denoising**: `fastNlMeansDenoisingColored` for noise reduction
2. **Contrast Enhancement**: `convertScaleAbs` with alpha/beta parameters
3. **Sharpening**: Custom kernel convolution
4. **CLAHE**: Adaptive histogram equalization for contrast

**Configuration:**

```python
config.image.enable_preprocessing = True
config.image.sharpen_kernel = 0.5
config.image.contrast_alpha = 1.2
config.image.contrast_beta = 10
config.image.denoise_strength = 10
```

### 5. Bounding Box Scaling

When images are resized for OCR, bounding boxes are automatically scaled back to original coordinates:

```python
scale_x = original_width / resized_width
scale_y = original_height / resized_height

scaled_box = [
    [point[0] * scale_x, point[1] * scale_y]
    for point in box
]
```

---

## Database Schema

### Supabase Table Structure

```sql
CREATE TABLE results (
    id BIGSERIAL PRIMARY KEY,
    file TEXT NOT NULL,                    -- Source filename
    ts TEXT NOT NULL,                      -- Timestamp
    text_index INTEGER NOT NULL,           -- Text element index
    text_type TEXT NOT NULL CHECK (        -- Text version type
        text_type IN ('raw', 'character_corrected', 'meaning_corrected')
    ),
    text TEXT NOT NULL,                    -- Actual text content
    confidence DECIMAL(5,4) DEFAULT 0.0,   -- OCR confidence (0.0-1.0)
    box JSONB DEFAULT '[]'::jsonb,         -- Bounding box coordinates
    created_by TEXT NOT NULL,              -- User/system identifier
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### Indexes

```sql
CREATE INDEX idx_results_file ON results(file);
CREATE INDEX idx_results_ts ON results(ts);
CREATE INDEX idx_results_text_type ON results(text_type);
CREATE INDEX idx_results_created_by ON results(created_by);
CREATE INDEX idx_results_created_at ON results(created_at);
```

### Row-Level Security (RLS)

```sql
-- Read access for all users
CREATE POLICY "Enable read access for all users" ON results
    FOR SELECT USING (true);

-- Insert access for all users (anonymous inserts)
CREATE POLICY "Enable insert for all users" ON results
    FOR INSERT WITH CHECK (true);

-- Update/Delete restricted to record owner
CREATE POLICY "Enable update for users based on created_by" ON results
    FOR UPDATE USING (auth.uid() = created_by);
```

### Data Model

Each detected text element is stored as **3 separate records**:

1. **Raw**: Original OCR output
2. **Character Corrected**: Turkish characters fixed
3. **Meaning Corrected**: Full context-aware correction

This allows:

- Comparison of correction quality
- Fallback to previous versions
- Quality analysis and metrics

### Batch Insert Optimization

The system uses batch inserts for efficiency:

```python
records_to_insert = []
for i, text in enumerate(texts):
    # Create 3 records per text
    records_to_insert.append(raw_record)
    records_to_insert.append(char_corrected_record)
    records_to_insert.append(meaning_corrected_record)

# Single database call
client.table("results").insert(records_to_insert).execute()
```

---

## Performance Optimizations

### 1. GPU Acceleration

**CUDA Support:**

- Automatic GPU detection
- Falls back to CPU if GPU unavailable
- Configurable GPU memory fraction

**Configuration:**

```python
# PaddleOCR automatically uses GPU if available
# No additional configuration needed
```

### 2. Threading & Concurrency

**Non-Blocking Initialization:**

```python
# PaddleOCR initialization in separate thread
init_thread = threading.Thread(target=init_paddleocr, daemon=True)
init_thread.start()

# Timeout mechanism prevents hanging
timeout = 15
while init_thread.is_alive() and (time.time() - start_time) < timeout:
    time.sleep(0.5)
```

**Connection Handling:**

- Sequential connection processing
- Configurable max connections
- Graceful connection cleanup

### 3. Memory Management

**Image Size Limits:**

```python
max_image_size = 20 * 1024 * 1024  # 20MB default
```

**Automatic Cleanup:**

```python
config.image.auto_cleanup = True  # Delete images after processing
```

### 4. Network Optimization

**Chunked Data Transfer:**

```python
# Receive data in chunks
while len(image_data) < size:
    chunk = conn.recv(min(size - len(image_data), 4096))
    image_data += chunk
```

**Buffer Size:**

```python
buffer_size = 1024 * 1024  # 1MB default
```

### 5. Database Optimization

- **Batch Inserts**: Multiple records in single transaction
- **Indexed Queries**: Strategic indexes on frequently queried columns
- **Connection Pooling**: Supabase client handles connection pooling
- **JSONB Storage**: Efficient bounding box storage

---

## Technical Details

### OCR Engine Initialization

The system uses a sophisticated initialization process:

1. **Primary Attempt**: Full PaddleOCR with timeout
2. **Fallback Attempt**: Basic PaddleOCR initialization
3. **Final Fallback**: Mock OCR for development

**Timeout Mechanism:**

- 15-second timeout prevents hanging
- Visual feedback with progress dots
- Graceful degradation

### Text Processing Pipeline

```
Raw OCR Text
    ↓
Character Correction (Gemini API)
    ↓
Meaning Correction (Gemini API)
    ↓
Database Storage (3 versions)
```

**Error Handling:**

- API failures fall back to previous version
- Timeout protection (30 seconds)
- Detailed error logging

### Image Processing Flow

```
Received Image
    ↓
Size Validation
    ↓
Decode (OpenCV)
    ↓
Save to Disk (optional)
    ↓
OCR Processing
    ├─→ Strategy Selection
    ├─→ Resize (if needed)
    └─→ PaddleOCR
    ↓
Result Parsing
    ├─→ Scale Bounding Boxes
    ├─→ Confidence Filtering
    └─→ Text Extraction
    ↓
Text Processing (optional)
    ├─→ Character Correction
    └─→ Meaning Correction
    ↓
Database Storage (optional)
    ↓
Cleanup (optional)
```

### Configuration Validation

The system validates configuration on startup:

```python
def validate(self) -> bool:
    assert 1 <= self.server.port <= 65535
    assert self.server.buffer_size > 0
    assert 0.0 <= self.ocr.confidence_threshold <= 1.0
    assert 0.0 <= self.ocr.text_similarity_threshold <= 1.0
    assert self.image.max_image_size > 0
```

### Logging System

**Multi-Level Logging:**

- Console output (INFO level)
- File logging (configurable level)
- Structured log format

**Log Format:**

```
[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s
```

**Multi-Language Messages:**

All log messages include TR/EN/RU translations:

```
TR: Mesaj | EN: Message | RU: Сообщение
```

---

## Development

### Project Structure

```
OPTIX/
├── src/
│   └── optix/              # Main package
│       ├── core/           # Core functionality
│       ├── network/        # Network layer
│       ├── database/       # Database integration
│       ├── utils/          # Utilities
│       └── config/         # Configuration
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── pyproject.toml         # Package configuration
├── env.example            # Environment template
├── supabase_schema.sql    # Database schema
└── README.md              # This file
```

### Development Setup

```bash
# Clone repository
git clone https://github.com/elzemeth/OPTIX.git
cd OPTIX

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### Code Style

The project follows PEP 8 with Black formatting:

- **Line Length**: 88 characters
- **Import Sorting**: isort with black profile
- **Type Hints**: mypy-compatible type annotations

### Testing

```bash
# Run tests (when available)
pytest tests/

# With coverage
pytest --cov=optix tests/
```

### Building

```bash
# Build distribution
python -m build

# Install from source
pip install -e .
```

---

## Troubleshooting

### Common Issues

#### 1. PaddleOCR Initialization Fails

**Symptoms:**

- "PaddleOCR initialization timed out"
- "Failed to import PaddleOCR"

**Solutions:**

```bash
# Reinstall PaddleOCR
pip uninstall paddleocr paddlepaddle
pip install paddleocr paddlepaddle

# For GPU support
pip install paddlepaddle-gpu

# Verify installation
python -c "from paddleocr import PaddleOCR; print('OK')"
```

#### 2. GPU Not Detected

**Symptoms:**

- OCR runs on CPU despite GPU available

**Solutions:**

```bash
# Verify CUDA installation
nvidia-smi

# Verify PaddlePaddle GPU support
python -c "import paddle; print(paddle.device.cuda.device_count())"

# Reinstall with GPU support
pip install paddlepaddle-gpu
```

#### 3. Database Connection Errors

**Symptoms:**

- "Database not available"
- "Failed to initialize database client"

**Solutions:**

- Verify `SUPABASE_URL` and `SUPABASE_KEY` in `.env`
- Check Supabase project status
- Verify RLS policies are correctly configured
- Run `fix_supabase_rls.sql` if needed

#### 4. Gemini API Errors

**Symptoms:**

- "Text processor not available"
- "API call failed"

**Solutions:**

- Verify `GEMINI_API_KEY` in `.env`
- Check API quota and limits
- Verify internet connectivity
- Check API key permissions

#### 5. Image Processing Errors

**Symptoms:**

- "Failed to decode image"
- "Image too large"

**Solutions:**

- Verify image format is supported
- Check `max_image_size` configuration
- Ensure sufficient disk space
- Verify image file integrity

### Debug Mode

Enable detailed logging:

```bash
# Set log level
export OPTIX_LOG_LEVEL=DEBUG

# Enable debug mode
export OPTIX_DEBUG=true

# Run server
python main.py
```

### Performance Tuning

**For High-Throughput:**

```python
config.server.max_connections = 10
config.image.auto_cleanup = True
config.image.ocr_processing_strategy = "minimal"
config.ocr.confidence_threshold = 0.7  # Filter low-confidence results
```

**For High Accuracy:**

```python
config.image.ocr_processing_strategy = "enhanced"
config.image.enable_preprocessing = True
config.ocr.confidence_threshold = 0.5  # Accept more results
```

---

## Performance Benchmarks

### Typical Performance (RTX 4070 Laptop GPU)

- **Image Processing**: ~500ms per image (1920x1080)
- **OCR Processing**: ~200-300ms per image
- **Text Correction**: ~100-200ms per text (Gemini API)
- **Database Insert**: ~50ms per batch

### Resource Usage

- **Memory**: ~2-4GB (with PaddleOCR models loaded)
- **GPU Memory**: ~1-2GB (with GPU acceleration)
- **CPU**: Moderate (primarily during OCR processing)

---

## Security Considerations

### API Keys

- Store API keys in `.env` file (never commit)
- Use environment variables in production
- Rotate keys regularly

### Database Security

- RLS policies restrict data access
- Use service role key only on server
- Implement authentication for production

### Network Security

- Use TLS/SSL for production deployments
- Implement authentication for client connections
- Rate limiting recommended for public APIs

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Contribution Guidelines

- Follow PEP 8 style guide
- Add tests for new features
- Update documentation
- Use multi-language messages (TR/EN/RU)

---

## Support

- **Issues**: [GitHub Issues](https://github.com/elzemeth/OPTIX/issues)
- **Documentation**: This README and inline code comments
- **Discussions**: [GitHub Discussions](https://github.com/elzemeth/OPTIX/discussions)

---

## Acknowledgments

- **PaddleOCR**: OCR engine and models
- **OpenCV**: Image processing library
- **Supabase**: Database infrastructure
- **Google Gemini**: AI text correction API

---

**Made with dedication by the OPTIX Team**

*Last Updated: 12.12.2025*
