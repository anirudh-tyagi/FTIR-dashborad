'use client';

export default function PolymerMatches({ matches }) {
  if (!matches || matches.length === 0) {
    return (
      <div className="bg-yellow-50 border-l-4 border-yellow-500 p-4 rounded-md">
        <p className="text-sm text-yellow-900">
          No polymer matches found with sufficient confidence. Try uploading a different spectrum.
        </p>
      </div>
    );
  }

  const getConfidenceColor = (confidence) => {
    if (confidence >= 80) return 'bg-green-100 text-green-800 border-green-300';
    if (confidence >= 60) return 'bg-blue-100 text-blue-800 border-blue-300';
    if (confidence >= 40) return 'bg-yellow-100 text-yellow-800 border-yellow-300';
    return 'bg-orange-100 text-orange-800 border-orange-300';
  };

  const getConfidenceBadge = (confidence) => {
    if (confidence >= 80) return { text: 'High', color: 'bg-green-500' };
    if (confidence >= 60) return { text: 'Good', color: 'bg-blue-500' };
    if (confidence >= 40) return { text: 'Medium', color: 'bg-yellow-500' };
    return { text: 'Low', color: 'bg-orange-500' };
  };

  return (
    <div className="space-y-4">
      {/* Top Match Highlight */}
      {matches.length > 0 && matches[0].confidence >= 60 && (
        <div className="bg-gradient-to-r from-green-50 to-blue-50 border-2 border-green-300 rounded-lg p-6">
          <div className="flex items-center justify-between mb-2">
            <h3 className="text-xl font-bold text-gray-800">
              Best Match: {matches[0].polymer}
            </h3>
            <div className="flex items-center space-x-2">
              <span className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-green-500 text-white">
                {matches[0].confidence}% Confidence
              </span>
            </div>
          </div>
          <p className="text-gray-700 mb-2">{matches[0].description}</p>
          <div className="text-sm text-gray-600">
            Matched {matches[0].matched_peaks} of {matches[0].total_key_peaks} key peaks
          </div>
        </div>
      )}

      {/* All Matches */}
      <div className="space-y-3">
        <h3 className="text-lg font-semibold text-gray-800">All Polymer Matches</h3>
        
        {matches.map((match, idx) => {
          const badge = getConfidenceBadge(match.confidence);
          
          return (
            <div
              key={idx}
              className={`border rounded-lg p-4 ${getConfidenceColor(match.confidence)}`}
            >
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <div className="flex items-center space-x-3 mb-2">
                    <h4 className="text-lg font-semibold text-gray-800">
                      {idx + 1}. {match.polymer}
                    </h4>
                    <span className={`inline-flex items-center px-2 py-0.5 rounded text-xs font-medium ${badge.color} text-white`}>
                      {badge.text}
                    </span>
                  </div>
                  
                  <p className="text-sm text-gray-700 mb-2">
                    {match.description}
                  </p>
                  
                  <div className="grid grid-cols-2 gap-2 text-sm">
                    <div>
                      <span className="text-gray-600">Confidence:</span>
                      <span className="ml-2 font-semibold">{match.confidence}%</span>
                    </div>
                    <div>
                      <span className="text-gray-600">Peaks Matched:</span>
                      <span className="ml-2 font-semibold">
                        {match.matched_peaks}/{match.total_key_peaks}
                      </span>
                    </div>
                  </div>
                  
                  {match.functional_groups && match.functional_groups.length > 0 && (
                    <div className="mt-3">
                      <p className="text-xs text-gray-600 mb-1">Key functional groups:</p>
                      <div className="flex flex-wrap gap-1">
                        {match.functional_groups.map((group, gidx) => (
                          <span
                            key={gidx}
                            className="inline-flex items-center px-2 py-0.5 rounded text-xs bg-white bg-opacity-70 text-gray-700 border border-gray-300"
                          >
                            {group}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
                
                {/* Confidence Progress Circle */}
                <div className="ml-4 flex-shrink-0">
                  <div className="relative w-16 h-16">
                    <svg className="w-16 h-16 transform -rotate-90">
                      <circle
                        cx="32"
                        cy="32"
                        r="28"
                        stroke="currentColor"
                        strokeWidth="4"
                        fill="none"
                        className="text-gray-200"
                      />
                      <circle
                        cx="32"
                        cy="32"
                        r="28"
                        stroke="currentColor"
                        strokeWidth="4"
                        fill="none"
                        strokeDasharray={`${2 * Math.PI * 28}`}
                        strokeDashoffset={`${2 * Math.PI * 28 * (1 - match.confidence / 100)}`}
                        className={badge.color.replace('bg-', 'text-')}
                        strokeLinecap="round"
                      />
                    </svg>
                    <div className="absolute inset-0 flex items-center justify-center">
                      <span className="text-sm font-bold text-gray-700">
                        {Math.round(match.confidence)}%
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Legend */}
      <div className="bg-gray-50 border border-gray-200 rounded-lg p-4 mt-4">
        <h4 className="text-sm font-semibold text-gray-700 mb-2">Confidence Scale:</h4>
        <div className="flex flex-wrap gap-3 text-xs">
          <div className="flex items-center">
            <div className="w-3 h-3 rounded-full bg-green-500 mr-1"></div>
            <span>High (≥80%)</span>
          </div>
          <div className="flex items-center">
            <div className="w-3 h-3 rounded-full bg-blue-500 mr-1"></div>
            <span>Good (60-79%)</span>
          </div>
          <div className="flex items-center">
            <div className="w-3 h-3 rounded-full bg-yellow-500 mr-1"></div>
            <span>Medium (40-59%)</span>
          </div>
          <div className="flex items-center">
            <div className="w-3 h-3 rounded-full bg-orange-500 mr-1"></div>
            <span>Low (30-39%)</span>
          </div>
        </div>
      </div>
    </div>
  );
}
