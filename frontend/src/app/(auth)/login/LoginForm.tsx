'use client';

import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { signIn } from 'next-auth/react';
import { useRouter } from 'next/navigation';
import { Film, Mail, Lock } from 'lucide-react';
import { FormInput } from '@/components/form/FormInput';
import { loginSchema, type LoginFormData } from '@/lib/validations';

export default function LoginForm() {
  const router = useRouter();
  const { register, handleSubmit, formState: { errors, isSubmitting }, setError } = useForm<LoginFormData>({
    resolver: zodResolver(loginSchema),
  });

  const onSubmit = async (data: LoginFormData) => {
    const res = await signIn('credentials', {
      redirect: false,
      email: data.email,
      password: data.password
    });

    if (res?.error) {
      setError('root', { message: 'Nieprawidłowy email lub hasło' });
    } else {
      router.push('/');
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center px-4 bg-gradient-to-br from-gray-50 via-red-50/30 to-gray-100">
      <div className="w-full max-w-sm bg-white/90 backdrop-blur-sm p-6 rounded-2xl shadow-lg border border-gray-200">
        <div className="flex flex-col items-center mb-6">
          <Film className="w-12 h-12 text-red-600 mb-2" />
          <h1 className="text-2xl font-bold text-gray-900">Zaloguj się</h1>
          <p className="text-gray-600 text-sm">do MovieManiac</p>
        </div>

        {errors.root && (
          <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded-lg">
            <p className="text-sm text-red-600">{errors.root.message}</p>
          </div>
        )}

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          <FormInput
            type="email"
            placeholder="Email"
            icon={<Mail className="w-5 h-5" />}
            disabled={isSubmitting}
            error={errors.email?.message}
            {...register('email')}
          />

          <FormInput
            type="password"
            placeholder="Hasło"
            icon={<Lock className="w-5 h-5" />}
            disabled={isSubmitting}
            error={errors.password?.message}
            {...register('password')}
          />

          <button
            type="submit"
            disabled={isSubmitting}
            className="w-full py-2 bg-red-600 text-white font-medium rounded-lg hover:bg-red-700 disabled:bg-gray-300 transition-colors"
          >
            {isSubmitting ? 'Logowanie...' : 'Zaloguj się'}
          </button>
        </form>

        <p className="mt-4 text-center text-xs text-gray-500">
          Skontaktuj się z administratorem, aby uzyskać dostęp
        </p>
      </div>
    </div>
  );
}