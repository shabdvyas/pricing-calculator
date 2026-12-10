"""Pricing Calculator — set a selling price from cost, margin, tax and discount."""
import sys


def price_from_cost(cost, margin_pct):
    return cost / (1 - margin_pct / 100)


def demo():
    cost, margin, tax, discount = 200.0, 40.0, 18.0, 10.0
    base = price_from_cost(cost, margin)
    after_discount = base * (1 - discount / 100)
    final = after_discount * (1 + tax / 100)
    print("=== Pricing Calculator (demo) ===")
    print(f"Product cost:      Rs {cost:,.0f}")
    print(f"Target margin:     {margin}%")
    print(f"List price:        Rs {base:,.2f}")
    print(f"After {discount}% discount: Rs {after_discount:,.2f}")
    print(f"Final price (+{tax}% tax): Rs {final:,.2f}")
    print(f"Profit per sale:   Rs {after_discount - cost:,.2f}")


def main():
    if "--demo" in sys.argv:
        demo()
        return
    print("=== Pricing Calculator ===")
    cost = float(input("Cost per unit (Rs): "))
    margin = float(input("Target profit margin (%): "))
    discount = float(input("Discount you plan to offer (%): ") or 0)
    tax = float(input("Tax/GST (%): ") or 0)
    base = price_from_cost(cost, margin)
    after_discount = base * (1 - discount / 100)
    final = after_discount * (1 + tax / 100)
    print(f"\nList price (before discount/tax): Rs {base:,.2f}")
    print(f"Price after {discount}% discount: Rs {after_discount:,.2f}")
    print(f"Final customer price (+{tax}% tax): Rs {final:,.2f}")
    print(f"Your profit per sale: Rs {after_discount - cost:,.2f}")


if __name__ == "__main__":
    main()
