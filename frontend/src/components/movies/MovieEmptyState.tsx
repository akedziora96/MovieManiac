'use client';

import { Film, Plus } from 'lucide-react';
import ImportForm from './ImportForm';
import { Button } from '@/components/ui/button';

export default function MovieEmptyState() {
  return (
    <div className="flex flex-col items-center justify-center py-16 px-4">
      <div className="bg-red-50 rounded-full p-6 mb-6">
        <Film className="w-16 h-16 text-red-600" />
      </div>

      <h2 className="text-2xl font-bold text-gray-900 mb-2">
        Twoja kolekcja filmów jest pusta
      </h2>

      <p className="text-gray-600 text-center mb-8 max-w-md">
        Zacznij budować swoją kolekcję filmów wyszukując je po reżyserze.
        Wpisz nazwisko ulubionego reżysera i dodaj jego filmy do swojego rejestru!
      </p>

      <ImportForm
        trigger={
          <Button className="bg-red-600 hover:bg-red-700">
            <Plus className="w-5 h-5 mr-2" />
            Zaimportuj filmy
          </Button>
        }
      />
    </div>
  );
}
