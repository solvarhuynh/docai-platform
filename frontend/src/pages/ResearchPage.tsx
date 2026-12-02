import { StatusBadge } from "../components/StatusBadge";

export function ResearchPage() {
  return (
    <section className="workspace-card">
      <div className="section-heading">
        <div>
          <p className="eyebrow">Research Lab</p>
          <h2>Evaluate contract extraction with verified evidence.</h2>
        </div>
        <StatusBadge label="PLANNED" />
      </div>
      <p>
        Compare Track A and Track B on the same contract split and clause
        annotations. This page does not display metrics until verified runs exist.
      </p>
      <div className="metric-list">
        {["Clause category", "Text and span", "Page evidence", "Coverage", "Latency"].map((metric) => (
          <span key={metric}>{metric}</span>
        ))}
      </div>
    </section>
  );
}
