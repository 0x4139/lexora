"use client";
import { loadStripe } from "@stripe/stripe-js";

const stripePromise = loadStripe(process.env.NEXT_PUBLIC_STRIPE_KEY!);

export default function CheckoutPage() {
  async function pay() {
    const stripe = await stripePromise;
    const res = await fetch("/api/checkout-session", { method: "POST" });
    const { id } = await res.json();
    await stripe?.redirectToCheckout({ sessionId: id });
  }
  return <button onClick={pay}>Comandă cu obligație de plată</button>;
}
