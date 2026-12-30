import { CraftGallery } from "@/components/craft-gallery";

export function Crafts() {
  return (
    <section id="crafts" className="crafts" aria-labelledby="crafts-title">
      <div className="shell">
        <div className="grid gap-6 lg:grid-cols-12 lg:items-end">
          <h2 id="crafts-title" className="display reveal lg:col-span-8">
            Four crafts, one way of thinking.
          </h2>
          <p className="body-copy reveal lg:col-span-4 lg:pb-3">
            A good product needs all of them at the same table, from the first sketch to the finished thing.
          </p>
        </div>
        <CraftGallery />
      </div>
    </section>
  );
}
