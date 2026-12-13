import type { LucideIcon } from "lucide-react";
import { EmptyStateCard } from "@/components/common/EmptyStateCard";
import { StatusBadge } from "@/components/common/StatusBadge";

interface ModulePlaceholderPageProps {
  title: string;
  description: string;
  phaseLabel: string;
  icon: LucideIcon;
  limitationsNote: string;
}

export function ModulePlaceholderPage({
  title,
  description,
  phaseLabel,
  icon,
  limitationsNote,
}: ModulePlaceholderPageProps) {
  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-2xl font-bold tracking-tight text-slate-900">{title}</h2>
          <p className="mt-1 text-sm text-slate-600">{description}</p>
        </div>
        <StatusBadge label={phaseLabel} variant="neutral" />
      </div>

      <EmptyStateCard
        icon={icon}
        title={`${title} is not collected yet`}
        description="This module will display real observations with source URLs and collection timestamps once its collector and schema are enabled."
        phaseNote={limitationsNote}
      />
    </div>
  );
}
