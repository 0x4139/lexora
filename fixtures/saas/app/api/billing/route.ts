import Stripe from "stripe";

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);

// Starts a subscription checkout for a workspace, or opens the billing portal.
export async function POST(req: Request) {
  const { workspaceId, priceId, portal } = await req.json();
  if (portal) {
    const session = await stripe.billingPortal.sessions.create({ customer: workspaceId, return_url: "https://exemplu-docs.ro/setari/facturare" });
    return Response.json({ url: session.url });
  }
  const session = await stripe.checkout.sessions.create({
    mode: "subscription",
    line_items: [{ price: priceId, quantity: 1 }],
    subscription_data: { metadata: { workspaceId } },
    success_url: "https://exemplu-docs.ro/setari/facturare?ok=1",
    cancel_url: "https://exemplu-docs.ro/preturi",
  });
  return Response.json({ url: session.url });
}
