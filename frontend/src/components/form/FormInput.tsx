import { forwardRef } from 'react';

type FormInputProps = {
  type: 'email' | 'password' | 'text';
  placeholder: string;
  icon: React.ReactNode;
  error?: string;
  disabled?: boolean;
} & React.InputHTMLAttributes<HTMLInputElement>;

export const FormInput = forwardRef<HTMLInputElement, FormInputProps>(
  ({ type, placeholder, icon, error, disabled, ...props }, ref) => {
    return (
      <div>
        <div className="relative">
          <div className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400">
            {icon}
          </div>
          <input
            ref={ref}
            type={type}
            placeholder={placeholder}
            disabled={disabled}
            className="w-full pl-10 pr-3 py-2 bg-white border border-gray-300 rounded text-gray-900 placeholder-gray-400 focus:ring-2 focus:ring-red-500 focus:border-red-500 disabled:bg-gray-100"
            {...props}
          />
        </div>
        {error && <p className="mt-1 text-sm text-red-600">{error}</p>}
      </div>
    );
  }
);

FormInput.displayName = 'FormInput';
