import { afterEach, describe, expect, it, vi } from 'vitest';
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { CalculatorForm } from '../src/components/CalculatorForm';
import { FORMULAS } from '../src/config/formulas';

const blockCoefficient = FORMULAS.find((f) => f.id === 'block-coefficient')!;

function mockResponse(init: {
  ok: boolean;
  status?: number;
  statusText?: string;
  json: () => Promise<unknown>;
}): Response {
  return init as unknown as Response;
}

describe('CalculatorForm', () => {
  const originalFetch = globalThis.fetch;

  afterEach(() => {
    globalThis.fetch = originalFetch;
    vi.restoreAllMocks();
  });

  it('renders formula title, description, and formula string', () => {
    render(<CalculatorForm formula={blockCoefficient} />);
    expect(screen.getByRole('heading', { name: /block coefficient/i })).toBeInTheDocument();
    expect(screen.getByText(/Ratio of displaced volume/i)).toBeInTheDocument();
    expect(screen.getByText(/Cb = ∇ \/ \(L × B × T\)/)).toBeInTheDocument();
  });

  it('renders one input per field with default values', () => {
    render(<CalculatorForm formula={blockCoefficient} />);
    blockCoefficient.fields.forEach((f) => {
      const input = screen.getByLabelText(
        new RegExp(f.label.split(' ')[0], 'i'),
      ) as HTMLInputElement;
      expect(input).toBeInTheDocument();
      expect(parseFloat(input.value)).toBe(f.defaultValue);
    });
  });

  it('submits and shows result on success', async () => {
    globalThis.fetch = vi.fn().mockResolvedValueOnce(
      mockResponse({
        ok: true,
        json: async () => ({
          name: 'Block Coefficient (Cb)',
          value: 0.65,
          unit: 'dimensionless',
          formula: 'Cb = ∇ / (L·B·T)',
          description: 'ratio',
        }),
      }),
    );

    const user = userEvent.setup();
    render(<CalculatorForm formula={blockCoefficient} />);
    await user.click(screen.getByRole('button', { name: /calculate/i }));

    await waitFor(() => {
      expect(screen.getByText(/Block Coefficient \(Cb\)/i)).toBeInTheDocument();
    });
    expect(screen.getByText(/0\.65/)).toBeInTheDocument();
  });

  it('shows error state on API failure', async () => {
    globalThis.fetch = vi.fn().mockResolvedValueOnce(
      mockResponse({
        ok: false,
        status: 422,
        statusText: 'Unprocessable',
        json: async () => ({ detail: "'volume' must be > 0" }),
      }),
    );

    const user = userEvent.setup();
    render(<CalculatorForm formula={blockCoefficient} />);
    await user.click(screen.getByRole('button', { name: /calculate/i }));

    await waitFor(() => {
      expect(screen.getByRole('alert')).toBeInTheDocument();
    });
    expect(screen.getByText(/must be > 0/i)).toBeInTheDocument();
  });

  it('clears previous result when the user edits an input', async () => {
    globalThis.fetch = vi.fn().mockResolvedValueOnce(
      mockResponse({
        ok: true,
        json: async () => ({
          name: 'Block Coefficient (Cb)',
          value: 0.65,
          unit: 'dimensionless',
          formula: 'Cb = ∇ / (L·B·T)',
          description: 'r',
        }),
      }),
    );

    const user = userEvent.setup();
    render(<CalculatorForm formula={blockCoefficient} />);
    await user.click(screen.getByRole('button', { name: /calculate/i }));
    await waitFor(() => screen.getByText(/0\.65/));

    const lengthInput = screen.getByLabelText(/length/i);
    await user.clear(lengthInput);
    await user.type(lengthInput, '150');
    expect(screen.queryByText(/0\.65/)).not.toBeInTheDocument();
  });
});
