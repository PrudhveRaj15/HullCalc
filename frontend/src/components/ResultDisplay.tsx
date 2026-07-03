import { CheckCircle2 } from 'lucide-react';
import type { CalculationResult } from '../types';

interface ResultDisplayProps {
  result: CalculationResult;
}

function formatValue(value: number): string {
  if (Math.abs(value) >= 1e5 || (Math.abs(value) < 0.001 && value !== 0)) {
    return value.toExponential(3);
  }
  return value.toLocaleString(undefined, { maximumFractionDigits: 4 });
}

export function ResultDisplay({ result }: ResultDisplayProps) {
  return (
    <div className="mt-4 rounded-lg border border-emerald-200 bg-emerald-50 p-4">
      <div className="flex items-start gap-2">
        <CheckCircle2 className="w-5 h-5 text-emerald-600 mt-0.5 flex-shrink-0" aria-hidden="true" />
        <div className="flex-1">
          <h3 className="font-semibold text-emerald-900">{result.name}</h3>
          <p className="mt-1 text-2xl font-bold text-emerald-700">
            {formatValue(result.value)}{' '}
            <span className="text-sm font-normal text-emerald-600">{result.unit}</span>
          </p>
          <p className="mt-2 text-sm text-emerald-800 font-mono">{result.formula}</p>
          <p className="mt-1 text-xs text-emerald-700">{result.description}</p>
        </div>
      </div>
    </div>
  );
}
