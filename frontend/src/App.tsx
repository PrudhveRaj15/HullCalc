import { useState } from 'react';
import { FORMULAS } from './config/formulas';
import { CalculatorForm } from './components/CalculatorForm';
import { Header } from './components/Header';
import { Footer } from './components/Footer';

export default function App() {
  const [activeId, setActiveId] = useState(FORMULAS[0].id);
  const active = FORMULAS.find((f) => f.id === activeId)!;

  return (
    <div className="min-h-screen flex flex-col">
      <Header />
      <main className="flex-1 max-w-5xl mx-auto w-full px-4 py-8">
        <nav className="mb-6 flex flex-wrap gap-2" role="tablist" aria-label="Formulas">
          {FORMULAS.map((f) => (
            <button
              key={f.id}
              role="tab"
              aria-selected={activeId === f.id}
              onClick={() => setActiveId(f.id)}
              className={`rounded-md px-3 py-1.5 text-sm font-medium transition-colors ${
                activeId === f.id
                  ? 'bg-ocean-600 text-white'
                  : 'bg-white text-slate-700 border border-slate-300 hover:bg-slate-50'
              }`}
            >
              <span className="font-mono mr-1">{f.shortName}</span>
              <span className="hidden sm:inline">— {f.title}</span>
            </button>
          ))}
        </nav>
        <CalculatorForm key={active.id} formula={active} />
      </main>
      <Footer />
    </div>
  );
}
