export default function MovieDetailSkeleton() {
  return (
    <div className="max-w-4xl mx-auto space-y-8 animate-pulse">
      <div className="h-6 bg-gray-200 rounded w-32" />

      <div className="bg-white rounded-2xl shadow-lg overflow-hidden">
        <div className="md:flex">
          <div className="md:w-1/3 bg-gray-100 flex items-center justify-center p-8">
            <div className="w-48 h-64 bg-gray-200 rounded-lg" />
          </div>

          <div className="md:w-2/3 p-8 space-y-4">
            <div className="h-8 bg-gray-200 rounded w-3/4" />
            <div className="space-y-3">
              <div className="h-6 bg-gray-200 rounded w-1/2" />
              <div className="h-6 bg-gray-200 rounded w-1/3" />
            </div>
            <div className="pt-6">
              <div className="h-12 bg-gray-200 rounded w-32" />
            </div>
          </div>
        </div>
      </div>

      <div className="bg-white rounded-2xl shadow-lg p-8">
        <div className="h-6 bg-gray-200 rounded w-40 mb-6" />
        <div className="space-y-4">
          <div className="h-24 bg-gray-200 rounded" />
          <div className="h-24 bg-gray-200 rounded" />
        </div>
      </div>
    </div>
  );
}
