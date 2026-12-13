import { useState } from "react";
import { NavLink, Outlet } from "react-router-dom";
import {
  Activity,
  BarChart3,
  Briefcase,
  Database,
  Globe,
  LayoutDashboard,
  Megaphone,
  Menu,
  Package,
  Settings,
  Sparkles,
  Users,
  Wand2,
  X,
} from "lucide-react";
import { cn } from "@/utils/cn";

const NAV_ITEMS = [
  { to: "/", label: "Dashboard", icon: LayoutDashboard, end: true },
  { to: "/market-research", label: "Market Research", icon: BarChart3 },
  { to: "/competitors", label: "Competitor Intelligence", icon: Briefcase },
  { to: "/advertisements", label: "Advertisement Intelligence", icon: Megaphone },
  { to: "/creatives", label: "Creative Intelligence", icon: Wand2 },
  { to: "/websites", label: "Website Intelligence", icon: Globe },
  { to: "/products", label: "Product Intelligence", icon: Package },
  { to: "/creators", label: "People & Creator Intelligence", icon: Users },
  { to: "/insights", label: "AI Insights", icon: Sparkles },
  { to: "/data-sources", label: "Data Sources", icon: Database },
  { to: "/jobs", label: "Collection Jobs", icon: Activity },
  { to: "/settings", label: "Settings", icon: Settings },
];

export function AppShell() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const renderLinks = (onNavigate?: () => void) => (
    <nav className="space-y-1 px-3 py-4" aria-label="Main navigation">
      {NAV_ITEMS.map((item) => {
        const Icon = item.icon;
        return (
          <NavLink
            key={item.to}
            to={item.to}
            end={item.end}
            onClick={onNavigate}
            className={({ isActive }) =>
              cn(
                "flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-colors",
                isActive
                  ? "bg-slate-900 text-white"
                  : "text-slate-600 hover:bg-slate-100 hover:text-slate-900",
              )
            }
          >
            <Icon className="h-4 w-4 shrink-0" />
            <span className="truncate">{item.label}</span>
          </NavLink>
        );
      })}
    </nav>
  );

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 lg:flex">
      {/* Desktop Sidebar */}
      <aside className="hidden w-64 shrink-0 border-r border-slate-200 bg-white lg:flex lg:flex-col">
        <div className="border-b border-slate-200 px-5 py-4">
          <p className="text-xs font-semibold uppercase tracking-wider text-indigo-600">
            Revenue Intelligence
          </p>
          <h1 className="mt-1 text-base font-bold text-slate-900">
            D2C Research Platform
          </h1>
          <p className="mt-0.5 text-xs text-slate-500">Phase 1: Foundation</p>
        </div>
        <div className="flex-1 overflow-y-auto">{renderLinks()}</div>
      </aside>

      {/* Mobile Header & Drawer */}
      <div className="flex items-center justify-between border-b border-slate-200 bg-white px-4 py-3 lg:hidden">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wider text-indigo-600">
            Revenue Intelligence
          </p>
          <p className="text-sm font-bold text-slate-900">D2C Research Platform</p>
        </div>
        <button
          type="button"
          onClick={() => setMobileMenuOpen((prev) => !prev)}
          className="rounded-lg border border-slate-200 p-2 text-slate-600 hover:bg-slate-100"
          aria-label="Toggle navigation menu"
        >
          {mobileMenuOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
        </button>
      </div>

      {mobileMenuOpen ? (
        <div className="border-b border-slate-200 bg-white lg:hidden">
          {renderLinks(() => setMobileMenuOpen(false))}
        </div>
      ) : null}

      {/* Main Content */}
      <main className="flex-1">
        <div className="mx-auto max-w-6xl px-4 py-6 sm:px-6 lg:px-8">
          <Outlet />
        </div>
      </main>
    </div>
  );
}
