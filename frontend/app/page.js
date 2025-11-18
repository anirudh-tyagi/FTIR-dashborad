'use client';

import { useState } from 'react';
import FileUpload from './components/FileUpload';
import SpectrumPlot from './components/SpectrumPlot';
import PeakTable from './components/PeakTable';
import CompositionAnalysis from './components/CompositionAnalysis';
import PolymerMatches from './components/PolymerMatches';
import './globals.css';

export default function Home() {
  const [analysisData, setAnalysisData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleAnalysisComplete = (data) => {
    setAnalysisData(data);
    setError(null);
  };

  const handleError = (err) => {
    setError(err);
    setAnalysisData(null);
  };

  const handleLoadingChange = (isLoading) => {
    setLoading(isLoading);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-2">
            FTIR Spectrum Analyzer
          </h1>
          <p className="text-gray-600 text-lg">
            Upload your FTIR data for comprehensive spectroscopic analysis
          </p>
        </div>

        {/* File Upload Section */}
        <div className="mb-8">
          <FileUpload
            onAnalysisComplete={handleAnalysisComplete}
            onError={handleError}
            onLoadingChange={handleLoadingChange}
          />
        </div>

        {/* Error Display */}
        {error && (
          <div className="mb-6 bg-red-50 border-l-4 border-red-500 p-4 rounded-md">
            <div className="flex">
              <div className="flex-shrink-0">
                <svg className="h-5 w-5 text-red-400" viewBox="0 0 20 20" fill="currentColor">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                </svg>
              </div>
              <div className="ml-3">
                <p className="text-sm text-red-700">{error}</p>
              </div>
            </div>
          </div>
        )}

        {/* Loading Indicator */}
        {loading && (
          <div className="flex justify-center items-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
            <span className="ml-3 text-gray-700">Analyzing spectrum...</span>
          </div>
        )}

        {/* Analysis Results */}
        {analysisData && !loading && (
          <div className="space-y-6">
            {/* Spectrum Plots */}
            <div className="bg-white rounded-lg shadow-lg p-6">
              <h2 className="text-2xl font-semibold text-gray-800 mb-4">
                Spectrum Visualization
              </h2>
              <SpectrumPlot data={analysisData} />
            </div>

            {/* Statistics Card */}
            {analysisData.statistics && (
              <div className="bg-white rounded-lg shadow-lg p-6">
                <h2 className="text-2xl font-semibold text-gray-800 mb-4">
                  Analysis Statistics
                </h2>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                  <div className="bg-blue-50 p-4 rounded-lg">
                    <p className="text-sm text-gray-600">Total Peaks</p>
                    <p className="text-2xl font-bold text-primary-600">
                      {analysisData.statistics.total_peaks}
                    </p>
                  </div>
                  <div className="bg-green-50 p-4 rounded-lg">
                    <p className="text-sm text-gray-600">Max Absorbance</p>
                    <p className="text-2xl font-bold text-green-600">
                      {analysisData.statistics.max_absorbance.toFixed(3)}
                    </p>
                  </div>
                  <div className="bg-purple-50 p-4 rounded-lg">
                    <p className="text-sm text-gray-600">Avg Intensity</p>
                    <p className="text-2xl font-bold text-purple-600">
                      {analysisData.statistics.average_intensity.toFixed(3)}
                    </p>
                  </div>
                  <div className="bg-orange-50 p-4 rounded-lg">
                    <p className="text-sm text-gray-600">Wavenumber Range</p>
                    <p className="text-lg font-bold text-orange-600">
                      {analysisData.statistics.wavenumber_range[0].toFixed(0)} - {analysisData.statistics.wavenumber_range[1].toFixed(0)}
                    </p>
                  </div>
                </div>
              </div>
            )}

            {/* Polymer Matches */}
            {analysisData.polymer_matches && (
              <div className="bg-white rounded-lg shadow-lg p-6">
                <h2 className="text-2xl font-semibold text-gray-800 mb-4">
                  Polymer Identification
                </h2>
                <PolymerMatches matches={analysisData.polymer_matches} />
              </div>
            )}

            {/* Composition Analysis */}
            {analysisData.composition && (
              <div className="bg-white rounded-lg shadow-lg p-6">
                <h2 className="text-2xl font-semibold text-gray-800 mb-4">
                  Chemical Composition
                </h2>
                <CompositionAnalysis composition={analysisData.composition} />
              </div>
            )}

            {/* Peak Table */}
            {analysisData.peaks && (
              <div className="bg-white rounded-lg shadow-lg p-6">
                <h2 className="text-2xl font-semibold text-gray-800 mb-4">
                  Detected Peaks & Annotations
                </h2>
                <PeakTable 
                  peaks={analysisData.peaks} 
                  annotations={analysisData.annotations}
                />
              </div>
            )}
          </div>
        )}

        {/* Info Card */}
        {!analysisData && !loading && (
          <div className="bg-white rounded-lg shadow-lg p-6 mt-8">
            <h2 className="text-xl font-semibold text-gray-800 mb-3">
              How to use this analyzer:
            </h2>
            <ol className="list-decimal list-inside space-y-2 text-gray-700">
              <li>Upload your FTIR CSV file (format: wavenumber, transmittance)</li>
              <li>The system will automatically process and analyze your spectrum</li>
              <li>View noise-reduced spectrum and detected peaks</li>
              <li>Examine functional group annotations</li>
              <li>Get polymer identification with confidence scores</li>
              <li>Review comprehensive chemical composition analysis</li>
            </ol>
          </div>
        )}
      </div>
    </div>
  );
}
