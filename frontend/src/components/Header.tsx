import { Anchor } from 'lucide-react';

export function Header() {
  return (
    <header className="bg-ocean-700 text-white shadow-lg">
      <div className="max-w-5xl mx-auto px-4 py-6 flex items-center gap-3">
        <Anchor className="w-8 h-8" aria-hidden="true" />
        <div>
          <h1 className="text-2xl font-bold">HullCalc</h1>
          <p className="text-ocean-100 text-sm">Naval architecture parameter calculator</p>
        </div>
      </div>
    </header>
  );
}
