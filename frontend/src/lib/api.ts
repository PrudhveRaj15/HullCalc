import type { ApiError, CalculationResult } from '../types';

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000';

export async function callCalculationEndpoint(
  endpoint: string,
  payload: Record<string, number>,
): Promise<CalculationResult> {
  const response = await fetch(`${API_BASE}${endpoint}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    const detail = await extractErrorDetail(response);
    const err: ApiError = { status: response.status, message: detail };
    throw err;
  }

  return (await response.json()) as CalculationResult;
}

async function extractErrorDetail(response: Response): Promise<string> {
  try {
    const body = await response.json();
    if (typeof body.detail === 'string') return body.detail;
    if (Array.isArray(body.detail)) {
      return body.detail
        .map((d: { loc?: (string | number)[]; msg?: string }) =>
          `${d.loc?.join('.') ?? '?'}: ${d.msg ?? '?'}`,
        )
        .join('; ');
    }
    return JSON.stringify(body);
  } catch {
    return `HTTP ${response.status} ${response.statusText}`;
  }
}
