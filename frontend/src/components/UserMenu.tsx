'use client';

import { signOut, useSession } from 'next-auth/react';
import { LogOut } from 'lucide-react';
import { Menu, MenuButton, MenuItem, MenuItems } from '@headlessui/react';
import { getInitials } from '@/lib/utils';

export default function UserMenu() {
  const { data: session } = useSession();
  const user = session?.user;

  return (
    <Menu>
      <MenuButton className="w-8 h-8 bg-red-600 text-white rounded-full flex items-center justify-center font-medium text-sm hover:bg-red-700 transition-colors">
        {getInitials(user?.name || '')}
      </MenuButton>

      <MenuItems
        anchor={{
          to: 'bottom end',
          gap: 8,
          padding: 8,
        }}
        className="w-56 bg-white rounded-lg shadow-lg border border-gray-200 py-2 focus:outline-none z-50"
      >
        <div className="px-4 py-2 border-b border-gray-200">
          <p className="text-sm text-gray-500">Zalogowany jako</p>
          <p className="text-sm font-medium text-gray-900 truncate">{user?.email}</p>
        </div>
        <MenuItem>
          <button
            onClick={() => signOut({ callbackUrl: '/login' })}
            className="w-full flex items-center gap-2 px-4 py-2 text-sm text-gray-700 hover:bg-gray-100 transition-colors"
          >
            <LogOut className="w-4 h-4" />
            Wyloguj
          </button>
        </MenuItem>
      </MenuItems>
    </Menu>
  );
}
