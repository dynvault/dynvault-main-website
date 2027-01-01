import type { ComponentProps } from "react";

/** The Dynvault symbol from the logo kit (03_Symbol), unchanged. The body takes the text colour. */
export function Mark(props: ComponentProps<"svg">) {
  return (
    <svg viewBox="0 0 360 480" aria-hidden focusable="false" {...props}>
      <path
        fill="currentColor"
        d="M120,0 H150 A30,30 0 0 1 180,30 V90 H120 A30,30 0 0 0 90,120 V360 A30,30 0 0 0 120,390 H240 A30,30 0 0 0 270,360 V240 H330 A30,30 0 0 1 360,270 V360 A120,120 0 0 1 240,480 H120 A120,120 0 0 1 0,360 V120 A120,120 0 0 1 120,0 Z"
      />
      <path className="mark-key" d="M180,90 H240 A30,30 0 0 1 270,120 V240 A90,90 0 0 1 180,150 Z" />
    </svg>
  );
}
