'use client';

import { useMemo } from 'react';
import dynamic from 'next/dynamic';

// Dynamically import Plot to avoid SSR issues
const Plot = dynamic(() => import('react-plotly.js'), { ssr: false });

export default function SpectrumPlot({ data }) {
  const { rawPlotData, processedPlotData, peaksPlotData } = useMemo(() => {
    if (!data || !data.raw_data || !data.processed_data) {
      return { rawPlotData: [], processedPlotData: [], peaksPlotData: [] };
    }

    // Raw spectrum trace
    const rawTrace = {
      x: data.raw_data.wavenumbers,
      y: data.raw_data.absorbance,
      type: 'scatter',
      mode: 'lines',
      name: 'Raw Spectrum',
      line: { color: 'rgba(99, 102, 241, 0.5)', width: 1 },
    };

    // Processed (smoothed) spectrum trace
    const processedTrace = {
      x: data.processed_data.wavenumbers,
      y: data.processed_data.smoothed_absorbance,
      type: 'scatter',
      mode: 'lines',
      name: 'Smoothed Spectrum',
      line: { color: 'rgb(59, 130, 246)', width: 2 },
    };

    // Peak annotations
    const peakTrace = data.peaks && data.peaks.wavenumbers ? {
      x: data.peaks.wavenumbers,
      y: data.peaks.intensities,
      type: 'scatter',
      mode: 'markers',
      name: 'Detected Peaks',
      marker: {
        color: 'rgb(239, 68, 68)',
        size: 8,
        symbol: 'triangle-down',
      },
      text: data.peaks.wavenumbers.map(w => `${w.toFixed(1)} cm⁻¹`),
      hovertemplate: '<b>%{text}</b><br>Absorbance: %{y:.3f}<extra></extra>',
    } : null;

    return {
      rawPlotData: [rawTrace],
      processedPlotData: [processedTrace, peakTrace].filter(Boolean),
      peaksPlotData: [processedTrace, peakTrace].filter(Boolean),
    };
  }, [data]);

  const layout = {
    xaxis: {
      title: 'Wavenumber (cm⁻¹)',
      autorange: 'reversed', // FTIR convention: high to low wavenumber
      gridcolor: 'rgba(156, 163, 175, 0.2)',
    },
    yaxis: {
      title: 'Absorbance',
      gridcolor: 'rgba(156, 163, 175, 0.2)',
    },
    hovermode: 'closest',
    showlegend: true,
    legend: {
      x: 0.02,
      y: 0.98,
      bgcolor: 'rgba(255, 255, 255, 0.8)',
      bordercolor: 'rgba(156, 163, 175, 0.5)',
      borderwidth: 1,
    },
    margin: { t: 30, r: 30, b: 50, l: 60 },
    paper_bgcolor: 'white',
    plot_bgcolor: 'rgba(249, 250, 251, 0.5)',
  };

  const config = {
    responsive: true,
    displayModeBar: true,
    modeBarButtonsToRemove: ['lasso2d', 'select2d'],
    displaylogo: false,
  };

  if (!data) {
    return null;
  }

  return (
    <div className="space-y-6">
      {/* Raw vs Processed Comparison */}
      <div className="border border-gray-200 rounded-lg p-4 bg-gray-50">
        <h3 className="text-lg font-semibold text-gray-700 mb-3">
          Raw vs. Noise-Reduced Spectrum
        </h3>
        <Plot
          data={[...rawPlotData, ...processedPlotData]}
          layout={{
            ...layout,
            title: '',
            height: 400,
          }}
          config={config}
          style={{ width: '100%' }}
          useResizeHandler={true}
        />
      </div>

      {/* Processed Spectrum with Peak Annotations */}
      <div className="border border-gray-200 rounded-lg p-4 bg-gray-50">
        <h3 className="text-lg font-semibold text-gray-700 mb-3">
          Annotated Spectrum with Detected Peaks
        </h3>
        <Plot
          data={peaksPlotData}
          layout={{
            ...layout,
            title: '',
            height: 450,
            annotations: data.peaks && data.annotations ? 
              data.peaks.wavenumbers.slice(0, 10).map((wavenumber, idx) => {
                const annotation = data.annotations[idx];
                const hasGroups = annotation && annotation.functional_groups.length > 0;
                
                return {
                  x: wavenumber,
                  y: data.peaks.intensities[idx],
                  text: hasGroups ? annotation.functional_groups[0].name : '',
                  showarrow: true,
                  arrowhead: 2,
                  arrowsize: 1,
                  arrowwidth: 1,
                  arrowcolor: 'rgba(107, 114, 128, 0.8)',
                  ax: 0,
                  ay: -40,
                  font: {
                    size: 9,
                    color: 'rgb(55, 65, 81)',
                  },
                  bgcolor: 'rgba(255, 255, 255, 0.9)',
                  bordercolor: 'rgba(156, 163, 175, 0.5)',
                  borderwidth: 1,
                  borderpad: 2,
                };
              }).filter(a => a.text) : [],
          }}
          config={config}
          style={{ width: '100%' }}
          useResizeHandler={true}
        />
      </div>
    </div>
  );
}
