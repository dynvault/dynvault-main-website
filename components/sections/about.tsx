import { Fragment } from "react";
import { Mark } from "@/components/mark";

const statement =
  "Dynvault is a team of like-minded thinkers, creators and engineers who believe great things happen when different perspectives come together.";

export function About() {
  return (
    <section id="about" className="about" aria-labelledby="about-title">
      <div className="shell about-body">
        <p className="about-statement">
          {statement.split(" ").map((word, index) => (
            <Fragment key={index}>
              <span>{word}</span>{" "}
            </Fragment>
          ))}
        </p>
        {/* The key drifts in and locks into the body. Narrow windows: a picture of its own between the words.
            Wide windows: large, behind them. */}
        <Mark className="about-mark" />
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
    </section>
  );
}
