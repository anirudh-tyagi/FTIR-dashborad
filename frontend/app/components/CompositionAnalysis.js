'use client';

export default function CompositionAnalysis({ composition }) {
  if (!composition || !composition.detected_functional_groups) {
    return (
      <p className="text-gray-500 text-center py-4">No composition data available</p>
    );
  }

  const functionalGroups = Object.entries(composition.detected_functional_groups);

  return (
    <div className="space-y-4">
      {/* Summary */}
      {composition.summary && (
        <div className="bg-blue-50 border-l-4 border-blue-500 p-4 rounded-md">
          <p className="text-sm text-blue-900 font-medium">
            {composition.summary}
          </p>
        </div>
      )}

      {/* Functional Groups Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {functionalGroups.map(([groupName, groupData], idx) => (
          <div
            key={idx}
            className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow"
          >
            <div className="flex justify-between items-start mb-2">
              <h3 className="text-md font-semibold text-gray-800">
                {groupName}
              </h3>
              <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-primary-100 text-primary-800">
                {groupData.count} {groupData.count === 1 ? 'peak' : 'peaks'}
              </span>
            </div>
            
            <p className="text-sm text-gray-600 mb-2">
              {groupData.description}
            </p>
            
            {groupData.compounds && groupData.compounds.length > 0 && (
              <div className="mt-2">
                <p className="text-xs text-gray-500 mb-1">Found in:</p>
                <div className="flex flex-wrap gap-1">
                  {groupData.compounds.map((compound, cidx) => (
                    <span
                      key={cidx}
                      className="inline-flex items-center px-2 py-0.5 rounded text-xs bg-gray-100 text-gray-700"
                    >
                      {compound}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        ))}
      </div>

      {/* Functional Group Count Chart */}
      <div className="mt-6">
        <h3 className="text-lg font-semibold text-gray-800 mb-3">
          Peak Count by Functional Group
        </h3>
        <div className="space-y-2">
          {functionalGroups
            .sort((a, b) => b[1].count - a[1].count)
            .slice(0, 10)
            .map(([groupName, groupData], idx) => {
              const maxCount = Math.max(...functionalGroups.map(([_, data]) => data.count));
              const percentage = (groupData.count / maxCount) * 100;
              
              return (
                <div key={idx} className="flex items-center">
                  <div className="w-48 text-sm text-gray-700 truncate" title={groupName}>
                    {groupName}
                  </div>
                  <div className="flex-1 ml-4">
                    <div className="bg-gray-200 rounded-full h-6 overflow-hidden">
                      <div
                        className="bg-gradient-to-r from-blue-500 to-primary-600 h-full flex items-center justify-end px-2"
                        style={{ width: `${percentage}%` }}
                      >
                        <span className="text-xs font-medium text-white">
                          {groupData.count}
                        </span>
                      </div>
                    </div>
                  </div>
                </div>
              );
            })}
        </div>
      </div>
    </div>
  );
}
