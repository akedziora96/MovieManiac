'use client';

import { useState } from 'react';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { Loader2, Plus, User } from 'lucide-react';
import { useImportMoviesByDirector } from '@/hooks/useMovies';
import {
  importByDirectorSchema,
  type ImportByDirectorFormData
} from '@/lib/validations';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '@/components/ui/dialog';
import {
  Tooltip,
  TooltipContent,
  TooltipProvider,
  TooltipTrigger,
} from '@/components/ui/tooltip';
import { Input } from '@/components/ui/input';
import { Button } from '@/components/ui/button';

type ImportFormProps = {
  trigger?: React.ReactNode;
};

export default function ImportForm({ trigger }: ImportFormProps = {}) {
  const [open, setOpen] = useState(false);

  const form = useForm<ImportByDirectorFormData>({
    resolver: zodResolver(importByDirectorSchema),
  });

  const importMutation = useImportMoviesByDirector();

  const onSubmit = (data: ImportByDirectorFormData) => {
    importMutation.mutate(data.director, {
      onSuccess: () => {
        form.reset();
        setOpen(false);
      },
    });
  };

  const defaultTrigger = (
    <Button size="icon" className="rounded-full bg-red-600 hover:bg-red-700">
      <Plus className="w-5 h-5" />
    </Button>
  );

  return (
    <TooltipProvider>
      <Dialog open={open} onOpenChange={setOpen}>
        {trigger ? (
          <DialogTrigger asChild>
            {trigger}
          </DialogTrigger>
        ) : (
          <Tooltip>
            <TooltipTrigger asChild>
              <DialogTrigger asChild>
                {defaultTrigger}
              </DialogTrigger>
            </TooltipTrigger>
            <TooltipContent side="bottom">
              <p>Importuj filmy</p>
            </TooltipContent>
          </Tooltip>
        )}
      <DialogContent className="sm:max-w-md">
        <DialogHeader>
          <DialogTitle>Importuj filmy po reżyserze</DialogTitle>
          <DialogDescription>
            Wyszukaj wszystkie filmy danego reżysera
          </DialogDescription>
        </DialogHeader>

        <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
          <div>
            <div className="flex items-center gap-2 mb-2">
              <User className="w-4 h-4 text-gray-500" />
              <label className="text-sm font-medium text-gray-700">
                Imię i nazwisko reżysera
              </label>
            </div>
            <Input
              type="text"
              placeholder="np. Christopher Nolan, Quentin Tarantino..."
              disabled={importMutation.isPending}
              autoFocus
              {...form.register('director')}
            />
            {form.formState.errors.director && (
              <p className="text-sm text-red-600 mt-1">{form.formState.errors.director.message}</p>
            )}
          </div>
          <div className="flex justify-end gap-3">
            <Button
              type="button"
              variant="outline"
              onClick={() => setOpen(false)}
              disabled={importMutation.isPending}
            >
              Anuluj
            </Button>
            <Button
              type="submit"
              disabled={importMutation.isPending}
              className="bg-red-600 hover:bg-red-700"
            >
              {importMutation.isPending ? (
                <>
                  <Loader2 className="w-4 h-4 animate-spin mr-2" />
                  Importuję...
                </>
              ) : (
                'Importuj'
              )}
            </Button>
          </div>
        </form>
      </DialogContent>
      </Dialog>
    </TooltipProvider>
  );
}
