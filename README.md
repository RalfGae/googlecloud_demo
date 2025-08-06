## Overview
This repository provides a simple terminal-based script using Googlecloud's API. It is designed for fast setup and experimentation with Googlecloud API for file storage.

## Features
- Test script for Googlecloud connection and file summary of specific folder
- Easy setup with a shell script
- Uses environment variables for API keys
- Google Cloud Storage demo script

## Files
- `googlecloud_demo.py`: Main script for Googlecloud interactions
- `requirements.txt`: Python dependencies
- `setup.sh`: Setup script for virtual environment and dependencies

## TODO for googlecloud_demo.py
### Implementation Tasks
- [ ] Create a new Service Account credential - Download Service Account file 
- [ ] Install Goolge Cloud Storage Python SDK
- [ ] Create new Bucket
- [ ] Upload to Bucket
- [ ] Download from Bucket

### Development Tasks
- [ ] Write unit tests
- [ ] Add API documentation
- [ ] Implement async operations
- [ ] Create usage examples
- [ ] Add retry mechanism for API calls

## Setup
1. **Clone this repository**
2. **Run the setup script:**
   ```bash
   bash setup.sh
   ```
3. **Set up your environment variables:**
   - Edit the `.env` file created by the setup script with:
     ```
     GOOGLE_APPLICATION_CREDENTIALS=path/to/your/ServiceKey_GoogleCloud.json
     BUCKET_NAME=your-bucket-name
     ```
4. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```

## Usage
Run the chatbot:
```bash
python3 googlecloud_demo.py
```

## Dependencies
- python-dotenv
- google-cloud-storage
- google-auth

*Note: Additional transitive dependencies will be automatically installed by pip.*

## License
MIT (or specify your license)