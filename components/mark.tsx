import type { ComponentProps } from "react";

/** The Dynvault mark, traced from assets/icon-512.png. The body takes the text colour. */
export function Mark(props: ComponentProps<"svg">) {
  return (
    <svg viewBox="125 80 262 349" aria-hidden focusable="false" {...props}>
      <path
        fill="currentColor"
        d="M125 166A86 86 0 0 1 211 80L240 80A16 16 0 0 1 256 96L256 147L207 147A16 16 0 0 0 191 163L191 346A18 18 0 0 0 209 364L303 364A18 18 0 0 0 321 346L321 256L369 256A18 18 0 0 1 387 274L387 341A88 88 0 0 1 299 429L213 429A88 88 0 0 1 125 341Z"
      />
      <path className="mark-key" d="M256 147H307A14 14 0 0 1 321 161V256H312A56 56 0 0 1 256 200Z" />
    </svg>
  );
}
