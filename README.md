# FTIR Dashboard

A web application for analyzing FTIR (Fourier Transform Infrared) spectroscopy data with automatic peak detection, functional group identification, and polymer matching.

## Features

- **File Upload**: Upload FTIR CSV files with drag-and-drop support
- **Noise Reduction**: Savitzky-Golay filter for spectrum smoothing
- **Peak Detection**: Automatic detection of absorption peaks using scipy
- **Peak Annotation**: Match detected peaks to functional groups
- **Chemical Composition Analysis**: Identify functional groups and their frequency
- **Polymer Identification**: Match spectra against known polymer signatures with confidence scores
- **Interactive Visualizations**: Plotly.js-powered interactive plots

## Tech Stack

### Frontend
- **Next.js 14** - React framework
- **Tailwind CSS** - Styling
- **Plotly.js** - Interactive data visualization
- **Axios** - HTTP client

### Backend
- **FastAPI** - Python web framework
- **NumPy** - Numerical computing
- **Pandas** - Data manipulation
- **SciPy** - Scientific computing (signal processing, peak detection)

## Project Structure

```
FTIR-dashboard/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── ftir_processor.py       # Data processing logic
│   ├── ftir_reference.py       # Reference database
│   └── requirements.txt        # Python dependencies
├── frontend/
│   ├── app/
│   │   ├── components/         # React components
│   │   ├── page.js             # Main page
│   │   ├── layout.js           # Root layout
│   │   └── globals.css         # Global styles
│   └── package.json
└── FTIR Raw Data Files/        # Sample data files
```

## Local Development Setup

### Prerequisites
- Python 3.8+
- Node.js 18+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the FastAPI server:
```bash
python3 main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## Running the Application

1. **Start the backend**: In one terminal, run the backend server
2. **Start the frontend**: In another terminal, run the frontend development server
3. **Access the app**: Open your browser to `http://localhost:3000`

## Usage

1. Upload an FTIR CSV file (format: wavenumber, transmittance)
2. View the analysis results including:
   - Raw vs. smoothed spectrum comparison
   - Detected peaks with annotations
   - Polymer identification results
   - Functional group composition
   - Peak table with detailed information

## API Endpoints

- `GET /` - API information
- `POST /api/analyze` - Upload and analyze FTIR file
- `GET /api/functional-groups` - Get reference database
- `GET /api/health` - Health check

## Data Format

Input CSV files should have the following format:
```csv
[Header row - optional]
cm-1,%T
4000.00,97.40
3999.00,97.40
...
```

- Column 1: Wavenumber (cm⁻¹)
- Column 2: Transmittance (%T)
