function NavigationButtons({ onBack, onHome }) {
  return (
    <div className="flex gap-3 mb-6">
      <button
        onClick={onBack}
        className="px-4 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-white transition cursor-pointer"
      >
        ← Back
      </button>

      <button
        onClick={onHome}
        className="px-4 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-white transition cursor-pointer"
      >
        ⌂ Home
      </button>
    </div>
  );
}

export default NavigationButtons;