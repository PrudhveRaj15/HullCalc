export type FormulaId =
  | 'block-coefficient'
  | 'displacement'
  | 'froude-number'
  | 'reynolds-number'
  | 'wetted-surface-area'
  | 'midship-coefficient';

export interface FormulaField {
  name: string;
  label: string;
  unit: string;
  defaultValue: number;
  min?: number;
  step?: number;
  hint?: string;
}

export interface FormulaConfig {
  id: FormulaId;
  title: string;
  shortName: string;
  endpoint: string;
  description: string;
  formula: string;
  fields: FormulaField[];
}

export interface CalculationResult {
  name: string;
  value: number;
  unit: string;
  formula: string;
  description: string;
}

export interface ApiError {
  status: number;
  message: string;
}
