"use client";

import { useEffect, useRef, useState } from "react";
import { navLinks } from "@/lib/site";

/** Desktop links with a marker that glides to the section being read. */
export function NavLinks() {
  const [active, setActive] = useState<string>(navLinks[0].href);
  const list = useRef<HTMLUListElement>(null);
  const marker = useRef<HTMLSpanElement>(null);

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) setActive(`#${entry.target.id}`);
        }
      },
      // A thin band just above the middle of the window decides.
      { rootMargin: "-40% 0px -59% 0px" },
    );
    for (const { href } of navLinks) {
      const section = document.querySelector(href);
      if (section) observer.observe(section);
    }
    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    const place = () => {
      const link = list.current?.querySelector<HTMLElement>(`a[href="${active}"]`);
      if (!link || !marker.current) return;
      marker.current.style.width = `${link.offsetWidth}px`;
      marker.current.style.translate = `${link.offsetLeft}px 0`;
      marker.current.style.opacity = "1";
    };
    place();
    const resize = new ResizeObserver(place);
    if (list.current) resize.observe(list.current);
    return () => resize.disconnect();
  }, [active]);

  return (
    <nav aria-label="Main" className="hidden lg:block">
      <ul ref={list} className="relative flex items-center">
        <span ref={marker} className="nav-marker" aria-hidden />
        {navLinks.map((link) => (
          <li key={link.href}>
            <a href={link.href} className="nav-link" aria-current={active === link.href ? "true" : undefined}>
              {link.label}
            </a>
          </li>
        ))}
      </ul>
    </nav>
  );
}
