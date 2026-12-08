# Transit Route TTS Pipeline

A complete pipeline for processing transit routes and generating audio announcements for transportation systems.

[Read in Russian](README_RU.md)

## Features

- **Route Processing**: Import and validate transit route data
- **JSON Configuration Generation**: Prepare configuration for OSRM/Silero TTS pipelines
- **Data Validation**: Comprehensive validation of route coordinates and parameters

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Process route data
python src/data_processor.py --input samples/sample_routes.csv --output processed.json
```

## Project Structure

```
├── src/                    # Core Python modules
├── samples/               # Example data files
├── requirements.txt       # Python dependencies
├── config.example.json    # Configuration template
└── README.md              # This file
```

## Configuration

Create `config.json` based on `config.example.json`:
```json
{
  "osrm": {
    "server": "http://router.project-osrm.org"
  },
  "tts": {
    "model": "silero_tts",
    "language": "ru"
  }
}
```

## License

MIT License