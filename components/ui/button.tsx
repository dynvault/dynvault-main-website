import { cva, type VariantProps } from "class-variance-authority";
import { Slot } from "radix-ui";
import type { ComponentProps } from "react";
import { cn } from "@/lib/utils";

/**
 * Every button carries the brand's one large corner. On hover or focus the
 * corner travels to the opposite side.
 */
const buttonVariants = cva(
  "group/button inline-flex items-center justify-center gap-2.5 whitespace-nowrap font-medium leaf-button transition-[border-radius,background-color,color] duration-500 ease-out-soft [&_svg]:size-[1.1em] [&_svg]:shrink-0",
  {
    variants: {
      variant: {
        ink: "bg-ink text-white hover:bg-steel",
        white: "bg-white text-ink hover:bg-sky",
        ghost: "border border-white/30 text-white hover:border-white hover:bg-white/10",
      },
      size: {
        sm: "h-10 px-4 text-[0.9375rem]",
        lg: "h-14 px-7 text-[1.0625rem]",
      },
    },
    defaultVariants: { variant: "ink", size: "lg" },
  },
);

type ButtonProps = ComponentProps<"button"> & VariantProps<typeof buttonVariants> & { asChild?: boolean };

export function Button({ className, variant, size, asChild = false, ...props }: ButtonProps) {
  const Comp = asChild ? Slot.Root : "button";
  return <Comp className={cn(buttonVariants({ variant, size }), className)} {...props} />;
}
