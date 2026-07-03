import { AlertCircle } from 'lucide-react';

interface ErrorMessageProps {
  message: string;
}

export function ErrorMessage({ message }: ErrorMessageProps) {
  return (
    <div
      className="mt-4 rounded-lg border border-rose-200 bg-rose-50 p-4 flex items-start gap-2"
      role="alert"
    >
      <AlertCircle className="w-5 h-5 text-rose-600 mt-0.5 flex-shrink-0" aria-hidden="true" />
      <div>
        <h3 className="font-semibold text-rose-900">Calculation failed</h3>
        <p className="mt-1 text-sm text-rose-800">{message}</p>
      </div>
    </div>
  );
}
