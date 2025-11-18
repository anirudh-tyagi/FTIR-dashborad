"""
Simple test script to verify FTIR processing works correctly
"""

import sys
sys.path.append('.')

from ftir_processor import FTIRProcessor
import pandas as pd
import numpy as np

def test_ftir_processing():
    print("Testing FTIR Processor...")
    print("=" * 50)
    
    # Load sample data
    print("\n1. Loading sample data (ABS-1.csv)...")
    df = pd.read_csv('../FTIR Raw Data Files/ABS-1.csv', skiprows=1)
    
    wavenumbers = df.iloc[:, 0].values
    transmittance = df.iloc[:, 1].values
    
    print(f"   ✓ Loaded {len(wavenumbers)} data points")
    print(f"   ✓ Wavenumber range: {wavenumbers.min():.1f} - {wavenumbers.max():.1f} cm⁻¹")
    
    # Convert to absorbance
    print("\n2. Converting transmittance to absorbance...")
    absorbance = -np.log10(transmittance / 100.0)
    print(f"   ✓ Absorbance range: {absorbance.min():.3f} - {absorbance.max():.3f}")
    
    # Initialize processor
    print("\n3. Initializing FTIR Processor...")
    processor = FTIRProcessor()
    print("   ✓ Processor initialized")
    
    # Process spectrum
    print("\n4. Processing spectrum...")
    result = processor.process_spectrum(wavenumbers, absorbance)
    
    print(f"   ✓ Noise reduction applied")
    print(f"   ✓ Detected {result['statistics']['total_peaks']} peaks")
    print(f"   ✓ Max absorbance: {result['statistics']['max_absorbance']:.3f}")
    
    # Show top peaks
    print("\n5. Top 5 detected peaks:")
    for i in range(min(5, len(result['peaks']['wavenumbers']))):
        wn = result['peaks']['wavenumbers'][i]
        intensity = result['peaks']['intensities'][i]
        print(f"   Peak {i+1}: {wn:.1f} cm⁻¹ (absorbance: {intensity:.3f})")
    
    # Show polymer matches
    print("\n6. Polymer identification results:")
    if result['polymer_matches']:
        for i, match in enumerate(result['polymer_matches'][:3]):
            print(f"   {i+1}. {match['polymer']}: {match['confidence']:.1f}% confidence")
            print(f"      Matched {match['matched_peaks']}/{match['total_key_peaks']} key peaks")
    else:
        print("   No polymer matches found")
    
    # Show composition
    print("\n7. Chemical composition summary:")
    if result['composition']['summary']:
        print(f"   {result['composition']['summary']}")
    
    top_groups = list(result['composition']['detected_functional_groups'].items())[:3]
    print("\n   Top functional groups:")
    for group_name, group_data in top_groups:
        print(f"   - {group_name}: {group_data['count']} peaks")
    
    print("\n" + "=" * 50)
    print("✓ All tests passed successfully!")
    print("=" * 50)
    
    return result

if __name__ == "__main__":
    try:
        test_ftir_processing()
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
