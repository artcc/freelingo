import { Button as ButtonPrimitive } from '@base-ui/react/button'
import { cva, type VariantProps } from 'class-variance-authority'

import { cn } from '@/lib/utils'

const buttonVariants = cva(
  "group/button select-none aria-invalid:border-fl-error-fg [&_svg]:pointer-events-none [&_svg]:shrink-0 [&_svg:not([class*='size-'])]:size-4",
  {
    variants: {
      variant: {
        default: 'fl-btn-primary',
        brand: 'fl-btn-brand',
        outline: 'fl-btn-secondary',
        secondary: 'fl-btn-secondary',
        ghost: 'fl-btn-text',
        destructive: 'fl-btn-danger',
        link: 'fl-btn-text underline',
      },
      size: {
        default: '',
        xs: 'fl-btn-compact',
        sm: 'fl-btn-compact',
        lg: 'px-6',
        icon: 'fl-btn-icon',
        'icon-xs': 'fl-btn-icon fl-btn-compact',
        'icon-sm': 'fl-btn-icon fl-btn-compact',
        'icon-lg': 'fl-btn-icon',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  }
)

function Button({
  className,
  variant = 'default',
  size = 'default',
  ...props
}: ButtonPrimitive.Props & VariantProps<typeof buttonVariants>) {
  return (
    <ButtonPrimitive
      data-slot="button"
      className={cn(buttonVariants({ variant, size, className }))}
      {...props}
    />
  )
}

export { Button, buttonVariants }
