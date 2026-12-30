import { TechnologyStack } from "@/components/technology-stack";

export function Technology() {
  return (
    <section id="technology" className="technology" aria-labelledby="technology-title">
      <div className="shell">
        <h2 id="technology-title" className="display reveal max-w-[11.5em]">
          Technology that connects the physical and digital worlds.
        </h2>
        <TechnologyStack />
      </div>
    </section>
  );
}
