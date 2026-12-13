import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import {
  Activity,
  BarChart3,
  Briefcase,
  Database,
  Globe,
  Megaphone,
  Package,
  Settings,
  Sparkles,
  Users,
  Wand2,
} from "lucide-react";
import { AppShell } from "@/components/layout/AppShell";
import { ModulePlaceholderPage } from "@/features/common/ModulePlaceholderPage";
import { DashboardPage } from "@/features/dashboard/DashboardPage";

export function AppRoutes() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<AppShell />}>
          <Route index element={<DashboardPage />} />
          <Route
            path="market-research"
            element={
              <ModulePlaceholderPage
                title="Market Research"
                description="Research projects, search-interest context, and public customer discussions."
                phaseLabel="Phase 3–6"
                icon={BarChart3}
                limitationsNote="Relative search interest and public discussions do not establish absolute market size."
              />
            }
          />
          <Route
            path="competitors"
            element={
              <ModulePlaceholderPage
                title="Competitor Intelligence"
                description="Tracked competitor brands, domains, offers, and public observations."
                phaseLabel="Phase 2–3"
                icon={Briefcase}
                limitationsNote="Public observations capture point-in-time snapshots, not private sales or profit."
              />
            }
          />
          <Route
            path="advertisements"
            element={
              <ModulePlaceholderPage
                title="Advertisement Intelligence"
                description="Public ad observations from Meta Ad Library, Google Ads Transparency, and TikTok Creative Center."
                phaseLabel="Phase 4"
                icon={Megaphone}
                limitationsNote="Public ad libraries do not expose actual ad spend, clicks, conversions, or ROAS."
              />
            }
          />
          <Route
            path="creatives"
            element={
              <ModulePlaceholderPage
                title="Creative Intelligence"
                description="Pretrained AI classification of ad formats, hooks, messaging angles, and offers."
                phaseLabel="Phase 5"
                icon={Wand2}
                limitationsNote="AI classification describes visible attributes only and cannot infer profitability."
              />
            }
          />
          <Route
            path="websites"
            element={
              <ModulePlaceholderPage
                title="Website Intelligence"
                description="Google PageSpeed Insights audits, Core Web Vitals, and permitted public page checks."
                phaseLabel="Phase 2"
                icon={Globe}
                limitationsNote="Page audits measure tested page conditions, not full checkout conversion."
              />
            }
          />
          <Route
            path="products"
            element={
              <ModulePlaceholderPage
                title="Product Intelligence"
                description="Observed public product listings, pricing history, and offer positioning."
                phaseLabel="Phase 3–6"
                icon={Package}
                limitationsNote="All prices preserve currency, source URL, and observation timestamp."
              />
            }
          />
          <Route
            path="creators"
            element={
              <ModulePlaceholderPage
                title="People & Creator Intelligence"
                description="Public creator discovery, content relevance, and visible engagement indicators."
                phaseLabel="Phase 6"
                icon={Users}
                limitationsNote="Public creator signals do not establish private demographics or attributed revenue."
              />
            }
          />
          <Route
            path="insights"
            element={
              <ModulePlaceholderPage
                title="AI Insights"
                description="Evidence-backed findings and recommendations linked directly to source records."
                phaseLabel="Phase 5"
                icon={Sparkles}
                limitationsNote="Every finding requires supporting source_records and explicit limitations."
              />
            }
          />
          <Route
            path="data-sources"
            element={
              <ModulePlaceholderPage
                title="Data Sources"
                description="Configured public APIs, manual CSV/JSON importers, and quota/policy status."
                phaseLabel="Phase 2–3"
                icon={Database}
                limitationsNote="Only permitted public sources and structured imports are supported."
              />
            }
          />
          <Route
            path="jobs"
            element={
              <ModulePlaceholderPage
                title="Collection Jobs"
                description="PostgreSQL-backed background collection and analysis job queue."
                phaseLabel="Phase 2"
                icon={Activity}
                limitationsNote="Long-running collections execute asynchronously via worker jobs."
              />
            }
          />
          <Route
            path="settings"
            element={
              <ModulePlaceholderPage
                title="Settings"
                description="Workspace, local Ollama model selection, and environment configuration."
                phaseLabel="Phase 1+"
                icon={Settings}
                limitationsNote="Credentials remain in backend environment configuration and are never exposed in React."
              />
            }
          />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
