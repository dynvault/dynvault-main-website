"use client";

import { X } from "lucide-react";
import Image from "next/image";
import { useRef, type RefObject } from "react";
import { ProductLink } from "@/components/product-link";
import { ShastraMark } from "@/components/shastra-mark";
import { Button, ButtonParts } from "@/components/ui/button";
import { Sheet, SheetClose, SheetContent, SheetTitle } from "@/components/ui/sheet";
import { navLinks, site } from "@/lib/site";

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
        {/* The logo and the button stay exactly where they were in the bar. */}
        <div className="flex h-[4.5rem] w-full shrink-0 items-center justify-between pt-1.5 pr-[1.125rem] pl-[1.875rem]">
          <SheetTitle className="sr-only">Menu</SheetTitle>
          <Image
            src="/brand/wordmark-white"
            alt=""
            width={800}
            height={209}
            sizes="128px"
            loading="eager"
            className="h-auto w-[7.25rem]"
          />
          <SheetClose className="grid size-12 place-items-center" aria-label="Close menu">
            <X aria-hidden className="size-6" />
          </SheetClose>
        </div>
        <nav aria-label="Mobile" className="menu-body">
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
                  className="menu-link"
                >
                  {link.label}
                </a>
              </li>
            ))}
          </ul>
          <div className="menu-foot">
            <a href={`mailto:${site.email}`} className="menu-email">
              {site.email}
            </a>
            <Button asChild className="w-full">
              <ProductLink>
                <ButtonParts icon={<ShastraMark />}>Explore SHASTRA</ButtonParts>
              </ProductLink>
            </Button>
          </div>
        </nav>
      </SheetContent>
    </Sheet>
  );
}
