import { afterEach, describe, expect, it, vi } from 'vitest';
import { callCalculationEndpoint } from '../src/lib/api';

function mockResponse(init: {
  ok: boolean;
  status?: number;
  statusText?: string;
  json: () => Promise<unknown>;
}): Response {
  return init as unknown as Response;
}

describe('callCalculationEndpoint', () => {
  const originalFetch = globalThis.fetch;

  afterEach(() => {
    globalThis.fetch = originalFetch;
    vi.restoreAllMocks();
  });

  it('returns parsed result on 200', async () => {
    globalThis.fetch = vi.fn().mockResolvedValueOnce(
      mockResponse({
        ok: true,
        json: async () => ({
          name: 'Cb',
          value: 0.65,
          unit: 'dimensionless',
          formula: 'Cb = ∇ / (L·B·T)',
          description: 'test',
        }),
      }),
    );

    const result = await callCalculationEndpoint('/api/v1/block-coefficient', {
      volume: 12480,
      length: 120,
      beam: 20,
      draught: 8,
    });

    expect(result.value).toBe(0.65);
    expect(result.unit).toBe('dimensionless');
  });

  it('throws ApiError on 422 with string detail', async () => {
    globalThis.fetch = vi.fn().mockResolvedValueOnce(
      mockResponse({
        ok: false,
        status: 422,
        statusText: 'Unprocessable Entity',
        json: async () => ({ detail: "'volume' must be > 0" }),
      }),
    );

    await expect(
      callCalculationEndpoint('/api/v1/block-coefficient', { volume: -1 }),
    ).rejects.toMatchObject({
      status: 422,
      message: expect.stringContaining('must be > 0'),
    });
  });

  it('throws ApiError on 422 with Pydantic validation array', async () => {
    globalThis.fetch = vi.fn().mockResolvedValueOnce(
      mockResponse({
        ok: false,
        status: 422,
        statusText: 'Unprocessable Entity',
        json: async () => ({
          detail: [{ loc: ['body', 'length'], msg: 'Field required' }],
        }),
      }),
    );

    await expect(callCalculationEndpoint('/api/v1/block-coefficient', {})).rejects.toMatchObject({
      status: 422,
      message: expect.stringContaining('length'),
    });
  });

  it('handles non-JSON error bodies gracefully', async () => {
    globalThis.fetch = vi.fn().mockResolvedValueOnce(
      mockResponse({
        ok: false,
        status: 500,
        statusText: 'Server Error',
        json: async () => {
          throw new Error('not json');
        },
      }),
    );

    await expect(callCalculationEndpoint('/api/v1/block-coefficient', {})).rejects.toMatchObject({
      status: 500,
      message: 'HTTP 500 Server Error',
    });
  });
});
