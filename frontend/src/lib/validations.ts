import { z } from 'zod';

export const loginSchema = z.object({
  email: z.string().email('Nieprawidłowy format email'),
  password: z.string().min(1, 'Hasło jest wymagane'),
});

export const importByDirectorSchema = z.object({
  director: z.string().min(1, 'Wpisz nazwisko reżysera').trim(),
});

export const reviewSchema = z.object({
  text: z.string().max(5000, 'Recenzja jest za długa').optional(),
});

export type LoginFormData = z.infer<typeof loginSchema>;
export type ImportByDirectorFormData = z.infer<typeof importByDirectorSchema>;
export type ReviewFormData = z.infer<typeof reviewSchema>;
