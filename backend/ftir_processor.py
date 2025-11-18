"""
FTIR Data Processor
Handles noise reduction, peak detection, annotation, and chemical composition identification
"""

import numpy as np
from scipy.signal import savgol_filter, find_peaks
from scipy.stats import pearsonr
from typing import Dict, List, Tuple, Any
import logging

from ftir_reference import FTIR_REFERENCE_DATABASE, POLYMER_SIGNATURES, get_reference_database

logger = logging.getLogger(__name__)


class FTIRProcessor:
    """
    Main processor for FTIR spectroscopy data analysis
    """
    
    def __init__(self):
        self.functional_groups = FTIR_REFERENCE_DATABASE
        self.polymer_signatures = POLYMER_SIGNATURES
    
    def process_spectrum(self, wavenumbers: np.ndarray, absorbance: np.ndarray) -> Dict[str, Any]:
        """
        Complete FTIR spectrum processing pipeline
        
        Args:
            wavenumbers: Array of wavenumbers (cm-1)
            absorbance: Array of absorbance values
            
        Returns:
            Dictionary containing all analysis results
        """
        try:
            # Step 1: Noise reduction
            smoothed_absorbance = self.apply_noise_reduction(absorbance)
            
            # Step 2: Peak detection
            peaks_info = self.detect_peaks(wavenumbers, smoothed_absorbance)
            
            # Step 3: Peak annotation with functional groups
            annotations = self.annotate_peaks(peaks_info['peak_wavenumbers'])
            
            # Step 4: Chemical composition identification
            composition = self.identify_composition(peaks_info['peak_wavenumbers'])
            
            # Step 5: Polymer matching
            polymer_matches = self.match_polymers(peaks_info['peak_wavenumbers'])
            
            return {
                'processed_data': {
                    'wavenumbers': wavenumbers.tolist(),
                    'smoothed_absorbance': smoothed_absorbance.tolist()
                },
                'peaks': {
                    'indices': peaks_info['peak_indices'],
                    'wavenumbers': peaks_info['peak_wavenumbers'],
                    'intensities': peaks_info['peak_intensities'],
                    'prominences': peaks_info['prominences']
                },
                'annotations': annotations,
                'composition': composition,
                'polymer_matches': polymer_matches,
                'statistics': {
                    'total_peaks': len(peaks_info['peak_wavenumbers']),
                    'average_intensity': float(np.mean(peaks_info['peak_intensities'])),
                    'max_absorbance': float(np.max(smoothed_absorbance)),
                    'wavenumber_range': [float(wavenumbers.min()), float(wavenumbers.max())]
                }
            }
        except Exception as e:
            logger.error(f"Error in spectrum processing: {e}")
            raise
    
    def apply_noise_reduction(self, absorbance: np.ndarray, 
                             window_length: int = 11, 
                             polyorder: int = 3) -> np.ndarray:
        """
        Apply Savitzky-Golay filter for noise reduction
        
        Args:
            absorbance: Raw absorbance data
            window_length: Length of the filter window (must be odd)
            polyorder: Order of the polynomial used to fit the samples
            
        Returns:
            Smoothed absorbance data
        """
        # Ensure window_length is odd and less than data length
        if window_length % 2 == 0:
            window_length += 1
        
        if window_length > len(absorbance):
            window_length = len(absorbance) if len(absorbance) % 2 == 1 else len(absorbance) - 1
        
        smoothed = savgol_filter(absorbance, window_length=window_length, polyorder=polyorder)
        return smoothed
    
    def detect_peaks(self, wavenumbers: np.ndarray, 
                     absorbance: np.ndarray,
                     height: float = None,
                     prominence: float = 0.01,
                     distance: int = 10) -> Dict[str, List]:
        """
        Detect peaks in the FTIR spectrum
        
        Args:
            wavenumbers: Wavenumber array
            absorbance: Absorbance array
            height: Minimum peak height
            prominence: Minimum peak prominence
            distance: Minimum distance between peaks
            
        Returns:
            Dictionary with peak information
        """
        # Find peaks
        peaks, properties = find_peaks(
            absorbance,
            height=height,
            prominence=prominence,
            distance=distance
        )
        
        # Extract peak information
        peak_wavenumbers = wavenumbers[peaks].tolist()
        peak_intensities = absorbance[peaks].tolist()
        prominences = properties['prominences'].tolist()
        
        # Sort by intensity (descending)
        sorted_indices = np.argsort(peak_intensities)[::-1]
        
        return {
            'peak_indices': peaks.tolist(),
            'peak_wavenumbers': [peak_wavenumbers[i] for i in sorted_indices],
            'peak_intensities': [peak_intensities[i] for i in sorted_indices],
            'prominences': [prominences[i] for i in sorted_indices]
        }
    
    def annotate_peaks(self, peak_wavenumbers: List[float]) -> List[Dict[str, Any]]:
        """
        Annotate detected peaks with functional group information
        
        Args:
            peak_wavenumbers: List of detected peak wavenumbers
            
        Returns:
            List of annotations for each peak
        """
        annotations = []
        
        for wavenumber in peak_wavenumbers:
            peak_annotations = {
                'wavenumber': wavenumber,
                'functional_groups': []
            }
            
            # Check against all functional groups
            for group_name, group_info in self.functional_groups.items():
                range_min, range_max = group_info['range']
                if range_min <= wavenumber <= range_max:
                    peak_annotations['functional_groups'].append({
                        'name': group_name,
                        'description': group_info['description'],
                        'intensity': group_info['intensity'],
                        'compounds': group_info['compounds']
                    })
            
            annotations.append(peak_annotations)
        
        return annotations
    
    def identify_composition(self, peak_wavenumbers: List[float]) -> Dict[str, Any]:
        """
        Identify likely chemical composition based on detected peaks
        
        Args:
            peak_wavenumbers: List of detected peak wavenumbers
            
        Returns:
            Dictionary with composition analysis
        """
        functional_group_counts = {}
        
        # Count occurrences of each functional group
        for wavenumber in peak_wavenumbers:
            for group_name, group_info in self.functional_groups.items():
                range_min, range_max = group_info['range']
                if range_min <= wavenumber <= range_max:
                    if group_name not in functional_group_counts:
                        functional_group_counts[group_name] = {
                            'count': 0,
                            'description': group_info['description'],
                            'compounds': group_info['compounds']
                        }
                    functional_group_counts[group_name]['count'] += 1
        
        # Sort by count
        sorted_groups = sorted(
            functional_group_counts.items(),
            key=lambda x: x[1]['count'],
            reverse=True
        )
        
        return {
            'detected_functional_groups': dict(sorted_groups),
            'summary': self._generate_composition_summary(dict(sorted_groups))
        }
    
    def _generate_composition_summary(self, functional_groups: Dict) -> str:
        """Generate a human-readable summary of the composition"""
        if not functional_groups:
            return "No functional groups detected with high confidence."
        
        top_groups = list(functional_groups.keys())[:5]
        summary = "Primary functional groups detected: " + ", ".join(top_groups[:3])
        
        return summary
    
    def match_polymers(self, peak_wavenumbers: List[float], 
                       tolerance: float = 20.0) -> List[Dict[str, Any]]:
        """
        Match detected peaks against known polymer signatures
        
        Args:
            peak_wavenumbers: List of detected peak wavenumbers
            tolerance: Tolerance for peak matching (cm-1)
            
        Returns:
            List of polymer matches with confidence scores
        """
        matches = []
        
        for polymer_name, signature in self.polymer_signatures.items():
            key_peaks = signature['key_peaks']
            matched_peaks = 0
            
            # Count how many key peaks are matched
            for key_peak in key_peaks:
                for detected_peak in peak_wavenumbers:
                    if abs(detected_peak - key_peak) <= tolerance:
                        matched_peaks += 1
                        break
            
            # Calculate confidence score
            confidence = (matched_peaks / len(key_peaks)) * 100
            
            if confidence > 30:  # Only include matches with >30% confidence
                matches.append({
                    'polymer': polymer_name,
                    'confidence': round(confidence, 2),
                    'matched_peaks': matched_peaks,
                    'total_key_peaks': len(key_peaks),
                    'description': signature['description'],
                    'functional_groups': signature['functional_groups']
                })
        
        # Sort by confidence
        matches.sort(key=lambda x: x['confidence'], reverse=True)
        
        return matches
    
    def calculate_similarity(self, spectrum1: np.ndarray, 
                           spectrum2: np.ndarray) -> float:
        """
        Calculate cosine similarity between two spectra
        
        Args:
            spectrum1: First spectrum
            spectrum2: Second spectrum (reference)
            
        Returns:
            Similarity score (0-1)
        """
        # Ensure same length
        min_len = min(len(spectrum1), len(spectrum2))
        s1 = spectrum1[:min_len]
        s2 = spectrum2[:min_len]
        
        # Cosine similarity
        dot_product = np.dot(s1, s2)
        norm1 = np.linalg.norm(s1)
        norm2 = np.linalg.norm(s2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        similarity = dot_product / (norm1 * norm2)
        return float(similarity)
    
    def get_reference_database(self) -> Dict:
        """Return the reference database"""
        return get_reference_database()
