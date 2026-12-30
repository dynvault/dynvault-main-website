export function About() {
  return (
    <section id="about" className="about" aria-labelledby="about-title">
      <div className="shell">
        <h2 id="about-title" className="display reveal max-w-[13em]">
          Built by curious minds. <span className="text-steel/55">Driven by meaningful ideas.</span>
        </h2>
        <div className="mt-12 grid gap-8 lg:mt-24 lg:grid-cols-12">
          <p className="lede reveal lg:col-span-6 lg:col-start-4 xl:col-span-5 xl:col-start-4">
            We&rsquo;re a team of like-minded thinkers, creators and engineers who believe great things happen when
            different perspectives come together.
          </p>
          <div className="body-copy reveal space-y-5 lg:col-span-6 lg:col-start-4 xl:col-span-4 xl:col-start-9">
            <p>
              We explore possibilities, challenge conventional thinking and bring ideas to life through thoughtful
              engineering and technology.
            </p>
            <p>
              Our goal is simple: identify real-world problems and build meaningful solutions by connecting hardware,
              software and intelligent systems.
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}
