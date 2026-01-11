import { Suspense } from 'react';
import Link from 'next/link';
import { Film } from 'lucide-react';
import UserMenu from './UserMenu';
import LikedBadge from './LikedBadge';

export default function Navbar() {
  return (
    <nav className="bg-white/80 backdrop-blur-md shadow-md sticky top-0 z-50">
      <div className="flex items-center justify-between w-full px-4 md:px-20 h-14">
        <Link href="/" className="flex items-center gap-2 text-gray-900">
          <Film className="h-7 w-7 text-red-600" />
          <span className="text-xl font-bold tracking-tight">MovieManiac</span>
        </Link>
        <div className="flex items-center gap-3">
          <Suspense fallback={null}>
            <LikedBadge />
          </Suspense>
          <UserMenu />
        </div>
      </div>
    </nav>
  );
}
