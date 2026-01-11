export default function MovieCardSkeleton() {
  return (
    <div className="flex flex-col rounded-2xl bg-white shadow-md animate-pulse">
      <div className="w-full">
        <div className="relative bg-gray-200 aspect-[2/3] rounded-t-2xl" />
        <div className="flex flex-col p-3 space-y-2">
          <div className="h-4 bg-gray-200 rounded w-3/4" />
          <div className="h-3 bg-gray-200 rounded w-1/2" />
          <div className="h-3 bg-gray-200 rounded w-1/3 mt-2" />
        </div>
      </div>
    </div>
  );
}
