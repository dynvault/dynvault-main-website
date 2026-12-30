"use client";

import { Menu } from "lucide-react";
import dynamic from "next/dynamic";
import { useRef, useState } from "react";

const loadPanel = () => import("./mobile-menu-panel");
const MobileMenuPanel = dynamic(loadPanel, { ssr: false });

/** The panel (and its dialog code) is fetched on first touch, not on page load. */
export function MobileMenu() {
  const trigger = useRef<HTMLButtonElement>(null);
  const [requested, setRequested] = useState(false);
  const [open, setOpen] = useState(false);

  return (
    <div className="lg:hidden">
      <button
        ref={trigger}
        type="button"
        aria-label="Open menu"
        aria-haspopup="dialog"
        aria-expanded={open}
        className="grid text-white size-12 place-items-center"
        onPointerDown={loadPanel}
        onFocus={loadPanel}
        onClick={() => {
          setRequested(true);
          setOpen(true);
        }}
      >
        <Menu aria-hidden className="size-6" />
      </button>
      {requested && <MobileMenuPanel open={open} onOpenChange={setOpen} trigger={trigger} />}
    </div>
  );
}
