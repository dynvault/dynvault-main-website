import Image from "next/image";

const statement =
  "Dynvault is a team of like-minded thinkers, creators and engineers who believe great things happen when different perspectives come together.";

export function About() {
  return (
    <section id="about" className="about" aria-labelledby="about-title">
      <div className="shell">
        <div className="about-quote">
          {/* Quotation marks cut from the blue key in the logo. */}
          <span className="quote-mark" aria-hidden>
            <span />
            <span />
          </span>
          {/* Each word turns from grey to ink as it scrolls up the window. */}
          <p className="about-statement">
            {statement.split(" ").map((word, index) => (
              <span key={index}>{`${word} `}</span>
            ))}
          </p>
        </div>
        <div className="about-body">
          <div className="about-figure">
            <Image
              src="/about/chip"
              alt="Close view inside the Dynvault mark: a processor engraved with the name Dynvault, lines of light running from it across the circuit board"
              width={2400}
              height={1800}
              sizes="(min-width: 64rem) 58vw, 100vw"
            />
          </div>
          <div className="about-story">
            <h2 id="about-title" className="about-title">
              Built by curious minds. Driven by meaningful ideas.
            </h2>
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
