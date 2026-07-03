import type { FormulaField } from '../types';

interface InputFieldProps {
  field: FormulaField;
  value: number;
  onChange: (value: number) => void;
  disabled?: boolean;
}

export function InputField({ field, value, onChange, disabled }: InputFieldProps) {
  const inputId = `input-${field.name}`;
  return (
    <div className="flex flex-col gap-1">
      <label htmlFor={inputId} className="text-sm font-medium text-slate-700">
        {field.label} <span className="text-slate-400 text-xs">({field.unit})</span>
      </label>
      <input
        id={inputId}
        type="number"
        value={value}
        onChange={(e) => onChange(parseFloat(e.target.value) || 0)}
        step={field.step ?? 'any'}
        min={field.min ?? 0}
        disabled={disabled}
        className="rounded-md border border-slate-300 px-3 py-2 text-slate-900 focus:border-ocean-500 focus:outline-none focus:ring-2 focus:ring-ocean-200 disabled:bg-slate-100 disabled:cursor-not-allowed"
      />
      {field.hint && <p className="text-xs text-slate-500">{field.hint}</p>}
    </div>
  );
}
