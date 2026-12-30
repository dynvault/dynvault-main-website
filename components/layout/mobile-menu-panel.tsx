"use client";

import { ArrowUpRight, X } from "lucide-react";
import { useRef, type RefObject } from "react";
import { ProductLink } from "@/components/product-link";
import { Button, ButtonParts } from "@/components/ui/button";
import { Sheet, SheetClose, SheetContent, SheetTitle } from "@/components/ui/sheet";
import { navLinks } from "@/lib/site";

type MobileMenuPanelProps = {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  trigger: RefObject<HTMLButtonElement | null>;
};

export default function MobileMenuPanel({ open, onOpenChange, trigger }: MobileMenuPanelProps) {
  /** Section to visit once the sheet has closed and released the page scroll. */
  const destination = useRef<string | null>(null);

  const handleClosed = (event: Event) => {
    event.preventDefault();
    const hash = destination.current;
    destination.current = null;
    if (!hash) {
      trigger.current?.focus();
      return;
    }
    window.history.pushState(null, "", hash);
    document.querySelector(hash)?.scrollIntoView();
  };

  return (
    <Sheet open={open} onOpenChange={onOpenChange}>
      <SheetContent className="lg:hidden" onCloseAutoFocus={handleClosed}>
        <div className="shell flex h-20 w-full shrink-0 items-center justify-between">
          <SheetTitle className="text-base font-medium">Menu</SheetTitle>
          <SheetClose className="-mr-3 grid size-12 place-items-center" aria-label="Close menu">
            <X aria-hidden className="size-6" />
          </SheetClose>
        </div>
        <nav aria-label="Mobile" className="shell flex w-full flex-1 flex-col justify-between gap-10 pt-6 pb-10">
          <ul>
            {navLinks.map((link) => (
              <li key={link.href} className="border-b border-white/15">
                <a
                  href={link.href}
                  onClick={(event) => {
                    event.preventDefault();
                    destination.current = link.href;
                    onOpenChange(false);
                  }}
                  className="block py-3.5 text-[2.25rem] leading-tight font-medium tracking-[-0.03em]"
                >
                  {link.label}
                </a>
              </li>
            ))}
          </ul>
          <Button asChild className="w-full">
            <ProductLink>
              <ButtonParts icon={<ArrowUpRight />}>Explore SHASTRA</ButtonParts>
            </ProductLink>
          </Button>
        </nav>
      </SheetContent>
    </Sheet>
  );
}
