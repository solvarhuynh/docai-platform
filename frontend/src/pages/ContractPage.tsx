import { WorkspacePlaceholder } from "../components/WorkspacePlaceholder";

export function ContractPage() {
  return (
    <WorkspacePlaceholder
      title="Contract Review"
      description="Review contract parties, dates and clause text with links to the source pages."
      steps={["Provide a multi-page contract", "Select Track A or Track B", "Review extracted clauses and page sources", "Compare every result with the original contract"]}
    />
  );
}
