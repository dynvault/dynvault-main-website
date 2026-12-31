import { cva, type VariantProps } from "class-variance-authority";
import { Slot } from "radix-ui";
import type { ComponentProps, ReactNode } from "react";
import { cn } from "@/lib/utils";

const buttonVariants = cva("btn", {
  variants: {
    variant: { white: "btn-white", ink: "btn-ink" },
    size: { sm: "btn-sm", lg: "btn-lg" },
  },
  defaultVariants: { variant: "white", size: "lg" },
});

type ButtonProps = ComponentProps<"button"> & VariantProps<typeof buttonVariants> & { asChild?: boolean };

/**
 * Built like the mark: a plain body and a blue key. The two parts sit slightly
 * apart and lock together on hover, focus or press.
 */
export function Button({ className, variant, size, asChild = false, ...props }: ButtonProps) {
  const Comp = asChild ? Slot.Root : "button";
  return <Comp className={cn(buttonVariants({ variant, size }), className)} {...props} />;
}

/** Contents of a Button: the label, and the icon that goes on the key. */
export function ButtonParts({ children, icon }: { children: ReactNode; icon: ReactNode }) {
  return (
    <>
      <span className="btn-body">{children}</span>
      <span className="btn-key" aria-hidden>
        {icon}
      </span>
    </>
  );
}
