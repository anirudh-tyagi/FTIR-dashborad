'use client';

export default function PeakTable({ peaks, annotations }) {
  if (!peaks || !peaks.wavenumbers || peaks.wavenumbers.length === 0) {
    return (
      <p className="text-gray-500 text-center py-4">No peaks detected</p>
    );
  }

  // Combine peaks with annotations
  const peakData = peaks.wavenumbers.map((wavenumber, idx) => ({
    wavenumber,
    intensity: peaks.intensities[idx],
    prominence: peaks.prominences[idx],
    annotation: annotations[idx],
  }));

  // Show top 20 peaks
  const displayPeaks = peakData.slice(0, 20);

  return (
    <div className="overflow-x-auto">
      <table className="min-w-full divide-y divide-gray-200">
        <thead className="bg-gray-50">
          <tr>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Rank
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Wavenumber (cm⁻¹)
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Absorbance
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Prominence
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Functional Groups
            </th>
          </tr>
        </thead>
        <tbody className="bg-white divide-y divide-gray-200">
          {displayPeaks.map((peak, idx) => (
            <tr key={idx} className={idx % 2 === 0 ? 'bg-white' : 'bg-gray-50'}>
              <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                {idx + 1}
              </td>
              <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-primary-600">
                {peak.wavenumber.toFixed(1)}
              </td>
              <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                {peak.intensity.toFixed(3)}
              </td>
              <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                {peak.prominence.toFixed(3)}
              </td>
              <td className="px-6 py-4 text-sm text-gray-900">
                {peak.annotation && peak.annotation.functional_groups.length > 0 ? (
                  <div className="space-y-1">
                    {peak.annotation.functional_groups.map((group, gidx) => (
                      <div key={gidx} className="flex items-start">
                        <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800 mr-2">
                          {group.name}
                        </span>
                        <span className="text-xs text-gray-500">
                          {group.description}
                        </span>
                      </div>
                    ))}
                  </div>
                ) : (
                  <span className="text-gray-400 italic">No match</span>
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
      
      {peakData.length > 20 && (
        <p className="text-sm text-gray-500 text-center mt-4">
          Showing top 20 of {peakData.length} detected peaks
        </p>
      )}
    </div>
  );
}
