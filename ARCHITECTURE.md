# FTIR Dashboard Architecture

## System Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│                     (Next.js + Tailwind CSS)                    │
└─────────────────────────────────────────────────────────────────┘
                                │
                                │ Upload CSV
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FILE UPLOAD COMPONENT                      │
│  • Drag & Drop Support                                          │
│  • CSV Validation                                               │
│  • Progress Indication                                          │
└─────────────────────────────────────────────────────────────────┘
                                │
                                │ POST /api/analyze
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FASTAPI BACKEND                            │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │              main.py (API Endpoints)                      │  │
│  │  • File upload handler                                    │  │
│  │  • CORS middleware                                        │  │
│  │  • Error handling                                         │  │
│  └───────────────────────────────────────────────────────────┘  │
│                                │                                 │
│                                ▼                                 │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │         ftir_processor.py (Core Logic)                    │  │
│  │                                                           │  │
│  │  1. Data Loading                                          │  │
│  │     └─> Parse CSV, convert T% to Absorbance              │  │
│  │                                                           │  │
│  │  2. Noise Reduction                                       │  │
│  │     └─> scipy.signal.savgol_filter()                     │  │
│  │                                                           │  │
│  │  3. Peak Detection                                        │  │
│  │     └─> scipy.signal.find_peaks()                        │  │
│  │                                                           │  │
│  │  4. Peak Annotation                                       │  │
│  │     └─> Match peaks to functional groups                 │  │
│  │                                                           │  │
│  │  5. Composition Analysis                                  │  │
│  │     └─> Count & categorize functional groups             │  │
│  │                                                           │  │
│  │  6. Polymer Matching                                      │  │
│  │     └─> Compare against reference library                │  │
│  │         Calculate confidence scores                       │  │
│  └───────────────────────────────────────────────────────────┘  │
│                                │                                 │
│                                ▼                                 │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │      ftir_reference.py (Reference Database)               │  │
│  │                                                           │  │
│  │  • Functional Groups Database                             │  │
│  │    - 20+ functional groups                                │  │
│  │    - Wavenumber ranges                                    │  │
│  │    - Intensity info                                       │  │
│  │    - Compound associations                                │  │
│  │                                                           │  │
│  │  • Polymer Signatures Database                            │  │
│  │    - 15+ common polymers                                  │  │
│  │    - Key characteristic peaks                             │  │
│  │    - Descriptions                                         │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                                │
                                │ JSON Response
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    VISUALIZATION LAYER                          │
│                      (Plotly.js Charts)                         │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  SpectrumPlot.js                                          │  │
│  │  • Raw vs Smoothed Spectrum                               │  │
│  │  • Peak Markers                                           │  │
│  │  • Interactive Zoom/Pan                                   │  │
│  └───────────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  PeakTable.js                                             │  │
│  │  • Sortable peak list                                     │  │
│  │  • Functional group tags                                  │  │
│  └───────────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  PolymerMatches.js                                        │  │
│  │  • Ranked polymer matches                                 │  │
│  │  • Confidence scores                                      │  │
│  │  • Visual indicators                                      │  │
│  └───────────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  CompositionAnalysis.js                                   │  │
│  │  • Functional group breakdown                             │  │
│  │  • Bar charts                                             │  │
│  │  • Summary statistics                                     │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

### 1. Input Processing
```
CSV File → Parse → Validate → Extract Data
                                    ↓
                    Wavenumbers + Transmittance
                                    ↓
                    Convert to Absorbance: A = -log₁₀(T/100)
```

### 2. Signal Processing
```
Raw Absorbance → Savitzky-Golay Filter → Smoothed Spectrum
                 (window=11, poly=3)
```

### 3. Peak Detection
```
Smoothed Spectrum → find_peaks() → Peak Indices
                    (prominence, distance)
                                    ↓
                    Extract: wavenumbers, intensities, prominences
```

### 4. Annotation & Matching
```
Peak Wavenumbers → Match against Reference DB → Functional Groups
                                                        ↓
                                            Count Occurrences
                                                        ↓
                                              Composition Analysis

Peak Wavenumbers → Match against Polymer DB → Confidence Scores
                   (tolerance ±20 cm⁻¹)              ↓
                                            Ranked Polymer List
```

## Technology Stack Details

### Backend (Python)
- **FastAPI**: Modern async web framework
- **NumPy**: Array operations, calculations
- **Pandas**: CSV parsing, data manipulation
- **SciPy**: Signal processing (filters, peak detection)
- **Uvicorn**: ASGI server

### Frontend (JavaScript/React)
- **Next.js 14**: React framework with SSR
- **React 18**: UI components
- **Plotly.js**: Interactive charts
- **Tailwind CSS**: Utility-first styling
- **Axios**: HTTP client

## Key Algorithms

### Savitzky-Golay Filter
- Polynomial smoothing filter
- Preserves peak shapes better than moving average
- Window length: 11 points
- Polynomial order: 3

### Peak Detection
- scipy.signal.find_peaks()
- Parameters:
  - Prominence: 0.01 (minimum peak prominence)
  - Distance: 10 (minimum distance between peaks)

### Polymer Matching
- Compare detected peaks against known signatures
- Tolerance: ±20 cm⁻¹
- Confidence = (matched_peaks / total_key_peaks) × 100%
- Threshold: 30% minimum confidence

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/api/analyze` | POST | Upload and analyze FTIR file |
| `/api/functional-groups` | GET | Get reference database |
| `/api/health` | GET | Health check |

## Response Structure

```json
{
  "raw_data": {
    "wavenumbers": [...],
    "transmittance": [...],
    "absorbance": [...]
  },
  "processed_data": {
    "wavenumbers": [...],
    "smoothed_absorbance": [...]
  },
  "peaks": {
    "indices": [...],
    "wavenumbers": [...],
    "intensities": [...],
    "prominences": [...]
  },
  "annotations": [
    {
      "wavenumber": 2237.5,
      "functional_groups": [
        {
          "name": "C≡N (Nitriles)",
          "description": "C≡N stretch",
          "intensity": "medium",
          "compounds": ["nitriles"]
        }
      ]
    }
  ],
  "composition": {
    "detected_functional_groups": {...},
    "summary": "..."
  },
  "polymer_matches": [
    {
      "polymer": "ABS",
      "confidence": 85.5,
      "matched_peaks": 7,
      "total_key_peaks": 9,
      "description": "...",
      "functional_groups": [...]
    }
  ],
  "statistics": {
    "total_peaks": 42,
    "average_intensity": 0.234,
    "max_absorbance": 1.567,
    "wavenumber_range": [400, 4000]
  }
}
```

## Performance Considerations

- CSV parsing: Handled by Pandas (efficient)
- Signal processing: NumPy vectorized operations (fast)
- Peak detection: Optimized scipy algorithm
- Frontend rendering: React virtualization for large datasets
- API: Async FastAPI for concurrent requests

## Security

- File type validation (CSV only)
- File size limits (configurable)
- CORS configured for localhost development
- Input sanitization
- Error handling and logging
