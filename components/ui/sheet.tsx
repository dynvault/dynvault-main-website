"use client";

import { Dialog } from "radix-ui";
import type { ComponentProps } from "react";
import { cn } from "@/lib/utils";

export const Sheet = Dialog.Root;
export const SheetClose = Dialog.Close;
export const SheetTitle = Dialog.Title;

export function SheetContent({ className, children, ...props }: ComponentProps<typeof Dialog.Content>) {
  return (
    <Dialog.Portal>
      <Dialog.Content
        aria-describedby={undefined}
        className={cn("sheet fixed inset-0 z-50 flex flex-col overflow-y-auto bg-ink text-white", className)}
        {...props}
      >
        {children}
      </Dialog.Content>
    </Dialog.Portal>
  );
}
