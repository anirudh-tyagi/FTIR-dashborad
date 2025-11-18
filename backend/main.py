from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import pandas as pd
import numpy as np
from io import StringIO
import logging

from ftir_processor import FTIRProcessor

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="FTIR Analysis API", version="1.0.0")

# CORS middleware
import os
allowed_origins = [
    "http://localhost:3000",  # Next.js development
    "http://localhost",       # Production nginx
    "http://frontend:3000",   # Docker internal
    "https://*.onrender.com", # Render production
]

# Add additional origins from environment variable if set
if os.getenv("ALLOWED_ORIGINS"):
    allowed_origins.extend(os.getenv("ALLOWED_ORIGINS").split(","))

# Allow all origins in production if RENDER environment
if os.getenv("RENDER"):
    allowed_origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize FTIR processor
processor = FTIRProcessor()


@app.get("/")
async def root():
    return {"message": "FTIR Analysis API", "version": "1.0.0"}


@app.post("/api/analyze")
async def analyze_ftir(file: UploadFile = File(...)):
    """
    Main endpoint to analyze FTIR data
    Accepts a CSV file and returns comprehensive analysis
    """
    try:
        # Read the uploaded file
        contents = await file.read()
        
        # Parse CSV
        try:
            df = pd.read_csv(StringIO(contents.decode('utf-8')), skiprows=1)
        except Exception as e:
            logger.error(f"CSV parsing error: {e}")
            raise HTTPException(status_code=400, detail="Invalid CSV format")
        
        # Validate data structure
        if df.shape[1] < 2:
            raise HTTPException(status_code=400, detail="CSV must have at least 2 columns (wavenumber and transmittance)")
        
        # Extract wavenumber and transmittance
        wavenumbers = df.iloc[:, 0].values
        transmittance = df.iloc[:, 1].values
        
        # Convert transmittance to absorbance (A = -log10(T/100))
        absorbance = -np.log10(transmittance / 100.0)
        
        # Process the data
        result = processor.process_spectrum(wavenumbers, absorbance)
        
        # Add original data
        result['raw_data'] = {
            'wavenumbers': wavenumbers.tolist(),
            'transmittance': transmittance.tolist(),
            'absorbance': absorbance.tolist()
        }
        
        return JSONResponse(content=result)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing file: {e}")
        raise HTTPException(status_code=500, detail=f"Error processing file: {str(e)}")


@app.get("/api/functional-groups")
async def get_functional_groups():
    """
    Returns the reference database of functional groups
    """
    return JSONResponse(content=processor.get_reference_database())


@app.get("/api/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
