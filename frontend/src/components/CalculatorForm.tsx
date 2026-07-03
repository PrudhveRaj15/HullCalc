import { useState, type FormEvent } from 'react';
import type { ApiError, CalculationResult, FormulaConfig } from '../types';
import { callCalculationEndpoint } from '../lib/api';
import { InputField } from './InputField';
import { ResultDisplay } from './ResultDisplay';
import { ErrorMessage } from './ErrorMessage';

interface CalculatorFormProps {
  formula: FormulaConfig;
}

export function CalculatorForm({ formula }: CalculatorFormProps) {
  const [values, setValues] = useState<Record<string, number>>(() =>
    Object.fromEntries(formula.fields.map((f) => [f.name, f.defaultValue])),
  );
  const [result, setResult] = useState<CalculationResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function handleSubmit(e: FormEvent) {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const data = await callCalculationEndpoint(formula.endpoint, values);
      setResult(data);
    } catch (err) {
      const apiErr = err as ApiError;
      setError(apiErr.message || 'Something went wrong');
    } finally {
      setLoading(false);
    }
  }

  function updateField(name: string, value: number) {
    setValues((prev) => ({ ...prev, [name]: value }));
    setResult(null);
    setError(null);
  }

  return (
    <form
      onSubmit={handleSubmit}
      className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm"
    >
      <div className="mb-4">
        <h2 className="text-xl font-semibold text-slate-900">{formula.title}</h2>
        <p className="mt-1 text-sm text-slate-600">{formula.description}</p>
        <p className="mt-2 font-mono text-sm text-ocean-700 bg-ocean-50 inline-block px-2 py-1 rounded">
          {formula.formula}
        </p>
      </div>
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {formula.fields.map((field) => (
          <InputField
            key={field.name}
            field={field}
            value={values[field.name]}
            onChange={(v) => updateField(field.name, v)}
            disabled={loading}
          />
        ))}
      </div>
      <button
        type="submit"
        disabled={loading}
        className="mt-6 w-full sm:w-auto rounded-md bg-ocean-600 px-6 py-2 font-medium text-white hover:bg-ocean-700 disabled:bg-slate-400 disabled:cursor-not-allowed focus:outline-none focus:ring-2 focus:ring-ocean-500 focus:ring-offset-2"
      >
        {loading ? 'Calculating…' : 'Calculate'}
      </button>
      {result && <ResultDisplay result={result} />}
      {error && <ErrorMessage message={error} />}
    </form>
  );
}
