import { StatusBadge } from "../components/StatusBadge";

export function HomePage() {
  return (
    <section className="hero-grid">
      <div>
        <p className="eyebrow">Contract Review Assistant</p>
        <h1>Review long contracts before signing.</h1>
        <p className="lead">
          DocAI is designed to find important clauses and present their original
          text with page references so people can review the contract themselves.
        </p>
      </div>
      <aside className="status-card">
        <p className="eyebrow">Processing status</p>
        <StatusBadge label="SCAFFOLD" />
        <p>The review workspace is a scaffold. Document extraction is not enabled yet.</p>
      </aside>
    </section>
  );
}
