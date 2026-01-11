import { getServerSession } from 'next-auth';
import { redirect } from 'next/navigation';
import { authOptions } from '@/lib/auth';
import LoginForm from './LoginForm';

export default async function LoginPage() {
  const session = await getServerSession(authOptions);

  // Only redirect if session is valid (no error)
  if (session && !session.error) {
    redirect('/');
  }

  return <LoginForm />;
}