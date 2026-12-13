import type { LucideIcon } from "lucide-react";

interface EmptyStateCardProps {
  icon: LucideIcon;
  title: string;
  description: string;
  phaseNote?: string;
}

export function EmptyStateCard({ icon: Icon, title, description, phaseNote }: EmptyStateCardProps) {
  return (
    <div className="rounded-xl border border-dashed border-slate-300 bg-white p-6 text-center shadow-sm">
      <div className="mx-auto flex h-10 w-10 items-center justify-center rounded-lg bg-slate-100 text-slate-600">
        <Icon className="h-5 w-5" />
      </div>
      <h3 className="mt-3 text-sm font-semibold text-slate-900">{title}</h3>
      <p className="mx-auto mt-1 max-w-md text-sm text-slate-500">{description}</p>
      {phaseNote ? (
        <p className="mt-3 text-xs font-medium text-slate-400">{phaseNote}</p>
      ) : null}
    </div>
  );
}
